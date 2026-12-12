"""SQLite WAL state & deduplication store and 0600 append-only audit logger."""

from __future__ import annotations

import os
import sqlite3
from datetime import UTC, datetime
from pathlib import Path

from referral_triage.schemas import AuditLogEntry


def _chmod_0600(path: Path) -> None:
    try:
        os.chmod(path, 0o600)
    except OSError:
        pass


class StateStore:
    """SQLite WAL store for O(1) SHA-256 deduplication and job state tracking."""

    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path), timeout=30.0)
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")
        return conn

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS processed_referrals (
                    sha256_hash TEXT PRIMARY KEY,
                    referral_id TEXT NOT NULL,
                    source_filename TEXT NOT NULL,
                    status TEXT NOT NULL,
                    priority_tier TEXT,
                    requires_human_review INTEGER,
                    processed_at TEXT NOT NULL
                )
                """
            )
            conn.commit()
        _chmod_0600(self.db_path)

    def is_duplicate(self, sha256_hash: str) -> bool:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT 1 FROM processed_referrals WHERE sha256_hash = ? AND status = 'completed'",
                (sha256_hash,),
            ).fetchone()
            return row is not None

    def record_completion(
        self,
        sha256_hash: str,
        referral_id: str,
        source_filename: str,
        priority_tier: str,
        requires_human_review: bool,
    ) -> None:
        now = datetime.now(UTC).isoformat()
        with self._connect() as conn:
            conn.execute(
                """
                INSERT OR REPLACE INTO processed_referrals
                (sha256_hash, referral_id, source_filename, status, priority_tier, requires_human_review, processed_at)
                VALUES (?, ?, ?, 'completed', ?, ?, ?)
                """,
                (
                    sha256_hash,
                    referral_id,
                    source_filename,
                    priority_tier,
                    int(requires_human_review),
                    now,
                ),
            )
            conn.commit()

    def record_failure(self, sha256_hash: str, source_filename: str) -> None:
        now = datetime.now(UTC).isoformat()
        with self._connect() as conn:
            conn.execute(
                """
                INSERT OR REPLACE INTO processed_referrals
                (sha256_hash, referral_id, source_filename, status, priority_tier, requires_human_review, processed_at)
                VALUES (?, '', ?, 'failed', NULL, 1, ?)
                """,
                (sha256_hash, source_filename, now),
            )
            conn.commit()


def append_audit_log(audit_log_path: Path, entry: AuditLogEntry) -> None:
    """Append a single AuditLogEntry JSON line with 0600 permissions."""
    audit_log_path.parent.mkdir(parents=True, exist_ok=True)
    line = entry.model_dump_json() + "\n"
    fd = os.open(str(audit_log_path), os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
    try:
        os.write(fd, line.encode("utf-8"))
    finally:
        os.close(fd)
    _chmod_0600(audit_log_path)


def write_secure_text(path: Path, content: str) -> None:
    """Write a file readable only by its owner (0600); outputs may hold patient details."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(str(path), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    try:
        os.write(fd, content.encode("utf-8"))
    finally:
        os.close(fd)
    _chmod_0600(path)
