from typing import Any, Dict, Optional


class SessionMemory:
    """
    Very simple in-memory session and customer memory manager.
    Designed for demo / Colab usage (no persistence).
    """

    def __init__(self) -> None:
        self.sessions: Dict[str, Dict[str, Any]] = {}
        self.customers: Dict[str, Dict[str, Any]] = {}

    def get_session(self, session_id: str) -> Dict[str, Any]:
        if session_id not in self.sessions:
            self.sessions[session_id] = {
                "messages": [],
                "metadata": {},
            }
        return self.sessions[session_id]

    def update_session(self, session_id: str, key: str, value: Any) -> None:
        session = self.get_session(session_id)
        session[key] = value

    def append_message(self, session_id: str, role: str, content: Any) -> None:
        session = self.get_session(session_id)
        session.setdefault("messages", []).append({"role": role, "content": content})

    def get_customer_profile(self, customer_id: str) -> Dict[str, Any]:
        if customer_id not in self.customers:
            self.customers[customer_id] = {
                "id": customer_id,
                "summary": "",
                "stats": {
                    "total_complaints": 0,
                    "high_severity_count": 0,
                },
            }
        return self.customers[customer_id]

    def update_customer_profile(self, customer_id: str, updates: Dict[str, Any]) -> None:
        profile = self.get_customer_profile(customer_id)
        profile.update(updates)

    def increment_customer_stat(self, customer_id: str, stat_key: str) -> None:
        profile = self.get_customer_profile(customer_id)
        stats = profile.setdefault("stats", {})
        stats[stat_key] = stats.get(stat_key, 0) + 1

    def get_session_metadata(self, session_id: str, key: str, default: Optional[Any] = None) -> Any:
        session = self.get_session(session_id)
        return session.get("metadata", {}).get(key, default)

    def set_session_metadata(self, session_id: str, key: str, value: Any) -> None:
        session = self.get_session(session_id)
        meta = session.setdefault("metadata", {})
        meta[key] = value
