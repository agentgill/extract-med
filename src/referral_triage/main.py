"""CLI entry point for the local medical referral prioritization service."""

from __future__ import annotations

import argparse
import asyncio
import logging
import os
import signal
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

os.environ.setdefault("PYDANTIC_AI_NO_BANNER", "1")

from rich.console import Console
from rich.table import Table

from referral_triage.config import Settings
from referral_triage.pipeline import ReferralPipeline, describe_error
from referral_triage.watcher import ReferralWatcher
from referral_triage.worklist import write_worklist

console = Console()


def _check_runtime_health(settings: Settings) -> int:
    url = f"{settings.llm_base_url.rstrip('/')}/models"
    console.print(f"Checking local LLM runtime at [cyan]{url}[/cyan]...")
    try:
        with urllib.request.urlopen(url, timeout=5) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            console.print(f"[green]OK[/green] (HTTP {resp.status}): {body[:300]}")
            return 0
    except urllib.error.URLError as exc:
        console.print(f"[red]Unreachable[/red]: {exc}")
        console.print(f"Start Ollama with `ollama serve` (if not already running) and pull `ollama pull {settings.model_name}`, or launch `litert-lm serve`.")
        return 1


async def _run_single_file(file_path: Path, settings: Settings, copy_only: bool) -> int:
    pipeline = ReferralPipeline(settings=settings)
    result = await pipeline.process_file(file_path, move_source=not copy_only)
    if result is None:
        if pipeline.last_error is not None:
            console.print(f"[red]Processing failed[/red] for {file_path}: {describe_error(pipeline.last_error)}")
            if not copy_only:
                console.print(f"Source and error details moved to {settings.failed_dir}")
        elif not file_path.exists() and copy_only:
            console.print(f"[red]File not found[/red]: {file_path}")
        else:
            console.print(f"[yellow]Skipped: this exact file was already processed successfully[/yellow]: {file_path}")
        return 1

    table = Table(title=f"Referral Triage Result: {result.referral_id}")
    table.add_column("Field", style="bold")
    table.add_column("Value")
    table.add_row("Priority Tier", result.priority_tier)
    table.add_row("Requires Human Review", str(result.requires_human_review))
    table.add_row("Confidence", f"{result.confidence_score:.2f}")
    table.add_row("Matched Rules", ", ".join(result.matched_criteria_rules) or "None")
    table.add_row("Safety Overrides", "; ".join(result.safety_overrides) or "None")
    table.add_row("Review Reasons", "; ".join(result.review_reasons) or "None")
    console.print(table)
    console.print(f"Reviewer worklist: {settings.worklist_path}")
    return 0


async def _run_watch(settings: Settings) -> int:
    pipeline = ReferralPipeline(settings=settings)
    watcher = ReferralWatcher(pipeline=pipeline, settings=settings)

    loop = asyncio.get_running_loop()
    for sig in (signal.SIGINT, signal.SIGTERM):
        try:
            loop.add_signal_handler(sig, watcher.stop)
        except NotImplementedError:
            pass

    console.print(
        f"[green]Watching[/green] {settings.inbound_dir} "
        f"(model={settings.model_name}, endpoint={settings.llm_base_url})"
    )
    await watcher.run()
    return 0


def cli(argv: list[str] | None = None) -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )
    parser = argparse.ArgumentParser(
        prog="referral-triage",
        description="Offline Apple Silicon medical referral prioritization service.",
    )
    parser.add_argument("--base-dir", type=Path, default=Path.cwd(), help="Workspace root directory")
    parser.add_argument("--model", type=str, default=None, help="Override local model name")
    parser.add_argument("--base-url", type=str, default=None, help="Override OpenAI-compatible base URL")
    parser.add_argument(
        "--criteria",
        type=Path,
        default=None,
        help="Triage criteria YAML to use instead of config/triage_criteria.yaml (or set REFERRAL_CRITERIA)",
    )
    parser.add_argument(
        "--red-flags",
        type=Path,
        default=None,
        help="Red-flag rules YAML to use instead of config/red_flags.yaml (or set REFERRAL_RED_FLAGS)",
    )

    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("watch", help="Watch io/inbound_referrals/ continuously")
    sub.add_parser("health", help="Verify local Ollama / LiteRT-LM endpoint availability")

    proc = sub.add_parser("process", help="Process a single referral document")
    proc.add_argument("file", type=Path, help="Path to PDF, DOCX, C-CDA XML, or image")
    proc.add_argument(
        "--keep-source",
        action="store_true",
        help="Do not relocate the source file into io/processing and io/output",
    )

    work = sub.add_parser("worklist", help="Rebuild the reviewer worklist page from stored results")
    work.add_argument("--open", action="store_true", help="Open the page in the default browser (macOS)")

    args = parser.parse_args(argv)
    default_settings = Settings(base_dir=args.base_dir)
    settings = Settings(
        base_dir=args.base_dir,
        model_name=args.model or default_settings.model_name,
        llm_base_url=args.base_url or default_settings.llm_base_url,
        criteria_path=args.criteria.expanduser() if args.criteria else default_settings.criteria_path,
        red_flags_file=args.red_flags.expanduser() if args.red_flags else default_settings.red_flags_file,
    )
    if settings.criteria_path is not None and not settings.criteria_path.is_file():
        parser.error(f"triage criteria file not found: {settings.criteria_path}")
    if settings.red_flags_file is not None and not settings.red_flags_file.is_file():
        parser.error(f"red-flag rules file not found: {settings.red_flags_file}")

    if args.command == "health":
        sys.exit(_check_runtime_health(settings))
    elif args.command == "process":
        sys.exit(asyncio.run(_run_single_file(args.file, settings, copy_only=args.keep_source)))
    elif args.command == "worklist":
        settings.ensure_directories()
        path = write_worklist(settings)
        console.print(f"Reviewer worklist written to {path}")
        if args.open:
            subprocess.run(["open", str(path)], check=False)
        sys.exit(0)
    elif args.command == "watch":
        sys.exit(asyncio.run(_run_watch(settings)))


if __name__ == "__main__":
    cli()
