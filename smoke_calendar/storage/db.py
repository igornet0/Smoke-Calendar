"""SQLite storage for smoke_days: date -> smoked (bool)."""
import sqlite3
import sys
from pathlib import Path
from datetime import date
from typing import Optional

_SCHEMA = """
CREATE TABLE IF NOT EXISTS smoke_days (
    date TEXT PRIMARY KEY,
    smoked INTEGER NOT NULL
);
"""

_conn: Optional[sqlite3.Connection] = None


def _db_path() -> Path:
    if sys.platform == "darwin":
        base = Path.home() / "Library" / "Application Support" / "SmokeCalendar"
    else:
        base = Path.cwd()
    base.mkdir(parents=True, exist_ok=True)
    return base / "smoke.db"


def init_db() -> None:
    """Create DB file and table if needed."""
    global _conn
    path = _db_path()
    _conn = sqlite3.connect(str(path))
    _conn.execute(_SCHEMA)
    _conn.commit()


def close_db() -> None:
    """Close the DB connection."""
    global _conn
    if _conn:
        _conn.close()
        _conn = None


def _get_conn() -> sqlite3.Connection:
    if _conn is None:
        init_db()
    assert _conn is not None
    return _conn


def get(d: date) -> Optional[bool]:
    """
    Return True if smoked, False if not smoked, None if no record.
    """
    conn = _get_conn()
    row = conn.execute(
        "SELECT smoked FROM smoke_days WHERE date = ?",
        (d.isoformat(),),
    ).fetchone()
    if row is None:
        return None
    return bool(row[0])


def set_entry(d: date, smoked: bool) -> None:
    """Insert or replace record for date."""
    conn = _get_conn()
    conn.execute(
        "INSERT OR REPLACE INTO smoke_days (date, smoked) VALUES (?, ?)",
        (d.isoformat(), 1 if smoked else 0),
    )
    conn.commit()
