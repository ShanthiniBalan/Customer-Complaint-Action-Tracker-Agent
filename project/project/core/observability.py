import json
import datetime
from typing import Any, Dict, Optional


def _timestamp() -> str:
    return datetime.datetime.utcnow().isoformat() + "Z"


def _log(level: str, session_id: Optional[str], event: str, data: Optional[Dict[str, Any]] = None) -> None:
    record = {
        "ts": _timestamp(),
        "level": level,
        "session_id": session_id,
        "event": event,
        "data": data or {},
    }
    print(json.dumps(record))


def log_info(session_id: Optional[str], event: str, data: Optional[Dict[str, Any]] = None) -> None:
    _log("INFO", session_id, event, data)


def log_error(session_id: Optional[str], event: str, data: Optional[Dict[str, Any]] = None) -> None:
    _log("ERROR", session_id, event, data)
