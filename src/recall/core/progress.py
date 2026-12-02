"""Persistence helpers for resuming unfinished recall sessions."""

import json
from pathlib import Path
from typing import Optional

from recall.core.session import RecallSession


def save_progress(path: Path, session: RecallSession, settings: dict) -> None:
    """Persist the active session so it can be resumed after exiting Recall."""
    if session.is_completed:
        path.unlink(missing_ok=True)
        return

    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        **settings,
        "current_level": session.current_level,
        "attempts": session.attempts,
        "hints_used": session.hints_used,
    }
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def load_progress(path: Path) -> Optional[dict]:
    """Load the saved session, returning None when it is missing or invalid."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else None
    except (OSError, json.JSONDecodeError):
        return None
