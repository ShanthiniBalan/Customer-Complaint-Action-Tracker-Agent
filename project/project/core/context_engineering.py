from typing import Any, Dict, Optional

from project.tools.tools import Tools
from project.memory.session_memory import SessionMemory


class ContextBuilder:
    """
    Builds simple contexts for each agent based on the design.
    """

    def __init__(self, tools: Tools, memory: SessionMemory) -> None:
        self.tools = tools
        self.memory = memory

    def build_planner_context(
        self,
        session_id: str,
        customer_id: Optional[str],
        complaint_text: str,
    ) -> Dict[str, Any]:
        session = self.memory.get_session(session_id)
        customer_profile = self.memory.get_customer_profile(customer_id) if customer_id else {}
        return {
            "complaint_summary": self.tools.summarize(complaint_text, max_chars=400),
            "customer_profile": customer_profile,
            "previous_messages": session.get("messages", []),
        }

    def build_worker_context(
        self,
        session_id: str,
        plan: Dict[str, Any],
        complaint_text: str,
    ) -> Dict[str, Any]:
        policy_snippet = self.tools.kb_search("SLA policy and tone guidelines for customer complaints")
        return {
            "plan": plan,
            "complaint_text": complaint_text,
            "policy_snippet": policy_snippet,
        }

    def build_evaluator_context(
        self,
        session_id: str,
        plan: Dict[str, Any],
        work_result: Dict[str, Any],
    ) -> Dict[str, Any]:
        return {
            "plan": plan,
            "work_result": work_result,
            "evaluation_rubric": {
                "dimensions": [
                    "clarity",
                    "tone",
                    "policy_compliance",
                    "root_cause_quality",
                ]
            },
        }
