from typing import Any, Dict, Optional

from project.tools.tools import Tools
from project.memory.session_memory import SessionMemory
from project.core.observability import log_info
from project.core.context_engineering import ContextBuilder


class Worker:
    """
    Worker agent:
    - Generates root-cause hypothesis and corrective actions.
    - Suggests SLA and customer-facing response.
    - Interacts with ticket "API" via tools.
    """

    def __init__(self, tools: Tools, memory: SessionMemory, context_builder: ContextBuilder) -> None:
        self.tools = tools
        self.memory = memory
        self.context_builder = context_builder
        self.name = "worker"

    def work(
        self,
        session_id: str,
        customer_id: Optional[str],
        complaint_text: str,
        plan: Dict[str, Any],
    ) -> Dict[str, Any]:
        ctx = self.context_builder.build_worker_context(
            session_id=session_id,
            plan=plan,
            complaint_text=complaint_text,
        )

        department = plan["department"]
        severity = plan["severity"]
        sla_hours = self.tools.calculate_sla_hours(severity)

        if "Refund" in plan["primary_issue"]:
            root_cause_summary = (
                "Likely delay or failure in the refund processing workflow, "
                "possibly due to a payment gateway or internal reconciliation lag."
            )
        elif "delay" in plan["primary_issue"].lower():
            root_cause_summary = (
                "Likely operations or logistics delay causing late service or delivery for the customer."
            )
        else:
            root_cause_summary = (
                "Preliminary assessment suggests a general service issue; more detailed investigation is needed."
            )

        internal_actions = [
            f"Assign complaint to {department} team.",
            "Review recent logs and transaction history for this customer.",
            "Confirm root cause and update ticket with final resolution notes.",
        ]

        customer_message = (
            "Dear Customer,\n\n"
            "Thank you for reaching out. We are sorry for the inconvenience caused. "
            f"Our {department} team is reviewing your case with {severity} priority. "
            f"We aim to provide a clear update or resolution within {sla_hours} hours.\n\n"
            "Best regards,\nSupport Team"
        )

        ticket_summary = self.tools.summarize(complaint_text, max_chars=160)
        ticket_data = self.tools.ticket_create(
            customer_id=customer_id or "anonymous",
            department=department,
            severity=severity,
            summary=ticket_summary,
        )

        work_result = {
            "department": department,
            "severity": severity,
            "sla_hours": sla_hours,
            "root_cause_summary": root_cause_summary,
            "internal_actions": internal_actions,
            "customer_message": customer_message,
            "ticket": ticket_data,
            "policy_snippet": ctx["policy_snippet"],
        }

        log_info(
            session_id,
            "worker_work_result_created",
            {
                "ticket_id": ticket_data["ticket_id"],
                "sla_hours": sla_hours,
            },
        )

        self.memory.append_message(session_id, "worker", work_result)
        return work_result
