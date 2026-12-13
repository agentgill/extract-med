"""Async watchdog folder observer with write-stabilization debounce and startup recovery."""

from __future__ import annotations

import asyncio
import logging
from pathlib import Path

from watchdog.events import (
    DirCreatedEvent,
    DirMovedEvent,
    FileCreatedEvent,
    FileMovedEvent,
    FileSystemEventHandler,
)
from watchdog.observers import Observer

from referral_triage.config import Settings
from referral_triage.pipeline import ReferralPipeline

logger = logging.getLogger(__name__)


async def wait_for_file_stability(
    file_path: Path,
    interval_seconds: float = 0.5,
    stable_checks: int = 3,
    max_attempts: int = 40,
) -> bool:
    """Poll file size until unchanged across consecutive checks."""
    last_size: int | None = None
    consecutive = 0

    for _ in range(max_attempts):
        if not file_path.exists():
            return False
        try:
            size = file_path.stat().st_size
        except OSError:
            return False

        if size > 0 and size == last_size:
            consecutive += 1
            if consecutive >= stable_checks:
                return True
        else:
            last_size = size
            consecutive = 0

        await asyncio.sleep(interval_seconds)

    return file_path.exists() and (last_size or 0) > 0


class _InboundEventHandler(FileSystemEventHandler):
    """Bridges watchdog thread callbacks safely into an asyncio.Queue."""

    def __init__(
        self,
        loop: asyncio.AbstractEventLoop,
        queue: asyncio.Queue[Path],
    ) -> None:
        super().__init__()
        self._loop = loop
        self._queue = queue

    def _enqueue(self, path_str: str) -> None:
        path = Path(path_str)
        if path.name.startswith(".") or path.is_dir():
            return
        self._loop.call_soon_threadsafe(self._queue.put_nowait, path)

    def on_created(self, event: DirCreatedEvent | FileCreatedEvent) -> None:
        if not event.is_directory:
            self._enqueue(str(event.src_path))

    def on_moved(self, event: DirMovedEvent | FileMovedEvent) -> None:
        if not event.is_directory:
            self._enqueue(str(event.dest_path))


class ReferralWatcher:
    """Monitors io/inbound_referrals/ with startup recovery and bounded worker concurrency."""

    def __init__(
        self,
        pipeline: ReferralPipeline,
        settings: Settings | None = None,
    ) -> None:
        self.pipeline = pipeline
        self.settings = settings or pipeline.settings
        self.queue: asyncio.Queue[Path] = asyncio.Queue()
        self._stop_event = asyncio.Event()

    def enqueue_startup_files(self) -> int:
        """Recover orphaned files in io/processing/ and enqueue waiting files in io/inbound_referrals/."""
        count = 0
        for folder in (self.settings.processing_dir, self.settings.inbound_dir):
            if not folder.exists():
                continue
            for path in sorted(folder.iterdir()):
                if path.is_file() and not path.name.startswith("."):
                    self.queue.put_nowait(path)
                    count += 1
        return count

    async def _worker(self, worker_id: int) -> None:
        while not self._stop_event.is_set():
            try:
                file_path = await asyncio.wait_for(self.queue.get(), timeout=0.5)
            except TimeoutError:
                continue

            try:
                stable = await wait_for_file_stability(
                    file_path,
                    interval_seconds=self.settings.debounce_interval_seconds,
                    stable_checks=self.settings.debounce_stable_checks,
                )
                if not stable:
                    logger.warning("Worker %d skipped unstable/missing file: %s", worker_id, file_path)
                    continue

                result = await self.pipeline.process_file(file_path, move_source=True)
                if result is not None:
                    logger.info(
                        "Processed %s -> %s (human_review=%s)",
                        result.referral_id,
                        result.priority_tier,
                        result.requires_human_review,
                    )
            except Exception:
                logger.exception("Worker %d encountered error processing %s", worker_id, file_path)
            finally:
                self.queue.task_done()

    async def run(self) -> None:
        """Start the watchdog observer and async worker pool until cancelled."""
        self.settings.ensure_directories()
        recovered = self.enqueue_startup_files()
        if recovered:
            logger.info("Startup recovery enqueued %d existing file(s).", recovered)

        loop = asyncio.get_running_loop()
        handler = _InboundEventHandler(loop=loop, queue=self.queue)
        observer = Observer()
        observer.schedule(handler, str(self.settings.inbound_dir), recursive=False)
        observer.start()

        workers = [
            asyncio.create_task(self._worker(i))
            for i in range(max(1, self.settings.max_workers))
        ]
        try:
            await self._stop_event.wait()
        finally:
            self._stop_event.set()
            observer.stop()
            observer.join(timeout=5.0)
            for w in workers:
                w.cancel()
            await asyncio.gather(*workers, return_exceptions=True)

    def stop(self) -> None:
        self._stop_event.set()
