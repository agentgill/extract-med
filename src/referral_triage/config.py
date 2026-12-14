"""Configuration, directory layout, and triage criteria loading."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from referral_triage.schemas import REVIEW_CONFIDENCE_FLOOR


def _path_from_env(name: str) -> Path | None:
    value = os.environ.get(name, "").strip()
    return Path(value).expanduser() if value else None


def _criteria_path_from_env() -> Path | None:
    return _path_from_env("REFERRAL_CRITERIA")


def _red_flags_file_from_env() -> Path | None:
    return _path_from_env("REFERRAL_RED_FLAGS")


@dataclass(frozen=True)
class Settings:
    """Runtime settings for the local referral triage pipeline."""

    base_dir: Path = field(default_factory=lambda: Path.cwd())
    model_name: str = field(
        default_factory=lambda: os.environ.get("REFERRAL_MODEL", "medgemma2:26b")
    )
    criteria_path: Path | None = field(default_factory=_criteria_path_from_env)
    red_flags_file: Path | None = field(default_factory=_red_flags_file_from_env)
    llm_base_url: str = field(
        default_factory=lambda: os.environ.get(
            "REFERRAL_LLM_BASE_URL", "http://localhost:11434/v1"
        )
    )
    llm_api_key: str = field(
        default_factory=lambda: os.environ.get("REFERRAL_LLM_API_KEY", "local-ollama")
    )
    confidence_threshold: float = REVIEW_CONFIDENCE_FLOOR
    max_retries: int = 3
    llm_max_output_tokens: int = 2000
    llm_request_timeout_seconds: float = 90.0
    inference_timeout_seconds: float = 240.0
    llm_connection_retries: int = 2
    llm_connection_retry_wait_seconds: float = 10.0
    llm_disable_thinking: bool = True
    enable_second_opinion: bool = True
    max_workers: int = 1
    max_vision_pages: int = 10
    max_text_chars: int = 24_000
    pdf_vision_dpi: int = 150
    pdf_min_words_per_page: int = 30
    debounce_interval_seconds: float = 0.5
    debounce_stable_checks: int = 3
    enable_macos_notifications: bool = False

    @property
    def config_path(self) -> Path:
        """Triage criteria file: `criteria_path` when set, otherwise the one under `config/`."""
        if self.criteria_path is not None:
            return self.criteria_path
        return self.base_dir / "config" / "triage_criteria.yaml"

    @property
    def red_flags_path(self) -> Path:
        """Red-flag rules file: `red_flags_file` when set, otherwise the one under `config/`."""
        if self.red_flags_file is not None:
            return self.red_flags_file
        return self.base_dir / "config" / "red_flags.yaml"

    @property
    def io_dir(self) -> Path:
        """Parent of every folder that referral documents and results pass through."""
        return self.base_dir / "io"

    @property
    def inbound_dir(self) -> Path:
        return self.io_dir / "inbound_referrals"

    @property
    def processing_dir(self) -> Path:
        return self.io_dir / "processing"

    @property
    def review_queue_dir(self) -> Path:
        return self.io_dir / "review_queue"

    @property
    def duplicates_dir(self) -> Path:
        return self.review_queue_dir / "duplicates"

    @property
    def failed_dir(self) -> Path:
        return self.review_queue_dir / "failed"

    @property
    def output_dir(self) -> Path:
        return self.io_dir / "output"

    @property
    def worklist_path(self) -> Path:
        return self.output_dir / "worklist.html"

    @property
    def audit_log_path(self) -> Path:
        return self.data_dir / "audit.jsonl"

    @property
    def data_dir(self) -> Path:
        return self.base_dir / "data"

    @property
    def state_db_path(self) -> Path:
        return self.data_dir / "state.db"

    def ensure_directories(self) -> None:
        """Create all runtime directories if they do not exist."""
        dirs = [
            self.inbound_dir,
            self.processing_dir,
            self.review_queue_dir,
            self.duplicates_dir,
            self.failed_dir,
            self.data_dir,
            *(self.output_dir / tier for tier in ("P1", "P2", "P3", "P4")),
        ]
        for directory in dirs:
            directory.mkdir(parents=True, exist_ok=True)


def load_triage_criteria(path: Path) -> dict[str, Any]:
    """Load and validate the YAML triage criteria configuration."""
    if not path.exists():
        raise FileNotFoundError(f"Triage criteria file not found: {path}")
    with path.open("r", encoding="utf-8") as fh:
        data = yaml.safe_load(fh)
    if not isinstance(data, dict) or "rules" not in data:
        raise ValueError(f"Invalid triage criteria format in {path}")
    return data


def criteria_rule_ids(criteria: dict[str, Any]) -> set[str]:
    """All rule_id values declared in the triage criteria."""
    ids: set[str] = set()
    for tier in (criteria.get("rules") or {}).values():
        for trigger in (tier or {}).get("triggers") or []:
            rule_id = trigger.get("rule_id")
            if rule_id:
                ids.add(str(rule_id))
    return ids


def load_red_flags(path: Path) -> list[dict[str, Any]]:
    """Load the deterministic red-flag definitions; an absent file means no red-flag checks."""
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as fh:
        data = yaml.safe_load(fh)
    if not isinstance(data, dict) or not isinstance(data.get("red_flags"), list):
        raise ValueError(f"Invalid red-flag format in {path}")
    return data["red_flags"]
