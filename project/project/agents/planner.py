from typing import Any, Dict, Optional

from project.tools.tools import Tools
from project.memory.session_memory import SessionMemory
from project.core.observability import log_info
from project.core.context_engineering import ContextBuilder


class Planner:
    """
    Planner agent:
    - Classifies department and severity.
    - Produces a high-level plan for handling the complaint.
    """

    def __init__(self, tools: Tools, memory: SessionMemory, context_builder: ContextBuilder) -> None:
        self.tools = tools
        self.memory = memory
        self.context_builder = context_builder
        self.name = "planner"

    def plan(
        self,
        session_id: str,
        customer_id: Optional[str],
        complaint_text: str,
    ) -> Dict[str, Any]:
        ctx = self.context_builder.build_planner_context(
            session_id=session_id,
            customer_id=customer_id,
            complaint_text=complaint_text,
        )
        classification = self.tools.classify_department_and_severity(complaint_text)
        department = classification["department"]
        severity = classification["severity"]

        primary_issue = "General complaint"
        lowered = complaint_text.lower()
        if "refund" in lowered:
            primary_issue = "Refund not processed"
        elif "late" in lowered or "delay" in lowered:
            primary_issue = "Service or delivery delay"
        elif "login" in lowered or "password" in lowered:
            primary_issue = "Authentication issue"

        required_actions = [
            "Analyze complaint text.",
            f"Identify root cause within {department}.",
            "Propose clear corrective actions.",
            "Draft empathetic customer response.",
        ]

        plan = {
            "department": department,
            "severity": severity,
            "primary_issue": primary_issue,
            "required_actions": required_actions,
            "customer_profile": ctx.get("customer_profile", {}),
        }

        log_info(
            session_id,
            "planner_plan_created",
            {
                "department": department,
                "severity": severity,
                "primary_issue": primary_issue,
            },
        )

        self.memory.append_message(session_id, "planner", plan)
        return plan
