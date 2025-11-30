from typing import Any, Dict


class Tools:
    """
    Collection of simple, demo-friendly tools used by agents.
    These are deterministic and require no external APIs.
    """

    def summarize(self, text: str, max_chars: int = 200) -> str:
        text = text.strip()
        if len(text) <= max_chars:
            return text
        return text[: max_chars - 3].rstrip() + "..."

    def sentiment(self, text: str) -> str:
        lowered = text.lower()
        if any(word in lowered for word in ["angry", "worst", "terrible", "hate", "bad", "refund"]):
            return "negative"
        if any(word in lowered for word in ["love", "great", "awesome", "good", "thanks"]):
            return "positive"
        return "neutral"

    def classify_department_and_severity(self, text: str) -> Dict[str, str]:
        lowered = text.lower()
        if any(word in lowered for word in ["payment", "card", "refund", "invoice", "billing"]):
            department = "Billing & Payments"
        elif any(word in lowered for word in ["delivery", "shipping", "courier", "delay", "package"]):
            department = "Delivery & Logistics"
        elif any(word in lowered for word in ["login", "app", "website", "crash", "bug", "error"]):
            department = "Technical Support"
        else:
            department = "General Support"

        sentiment_label = self.sentiment(text)
        if "angry" in lowered or "worst" in lowered or sentiment_label == "negative":
            severity = "High"
        else:
            severity = "Medium"

        return {"department": department, "severity": severity}

    def calculate_sla_hours(self, severity: str) -> int:
        mapping = {
            "Critical": 4,
            "High": 24,
            "Medium": 72,
            "Low": 120,
        }
        return mapping.get(severity, 72)

    def ticket_create(self, customer_id: str, department: str, severity: str, summary: str) -> Dict[str, Any]:
        ticket_id = f"T-{abs(hash((customer_id, department, severity, summary))) % 100000}"
        return {
            "ticket_id": ticket_id,
            "customer_id": customer_id,
            "department": department,
            "severity": severity,
            "summary": summary,
            "status": "OPEN",
        }

    def ticket_update(self, ticket_id: str, updates: Dict[str, Any]) -> Dict[str, Any]:
        updated = {"ticket_id": ticket_id}
        updated.update(updates)
        return updated

    def kb_search(self, query: str) -> str:
        return (
            "Relevant policy snippet for query: "
            f"'{query}'. For high severity issues, respond within 24 hours with a clear action plan."
        )
