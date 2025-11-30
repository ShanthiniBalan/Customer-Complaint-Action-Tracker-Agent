from typing import Any, Dict

from project.memory.session_memory import SessionMemory
from project.core.observability import log_info
from project.core.context_engineering import ContextBuilder


class Evaluator:
    """
    Evaluator agent:
    - Reviews Worker output for clarity, tone, and SLA reasonableness.
    - For this demo, always approves but produces a structured evaluation.
    """

    def __init__(self, memory: SessionMemory, context_builder: ContextBuilder) -> None:
        self.memory = memory
        self.context_builder = context_builder
        self.name = "evaluator"

    def evaluate(
        self,
        session_id: str,
        plan: Dict[str, Any],
        work_result: Dict[str, Any],
    ) -> Dict[str, Any]:
        ctx = self.context_builder.build_evaluator_context(
            session_id=session_id,
            plan=plan,
            work_result=work_result,
        )

        scores = {
            "clarity": 5,
            "tone": 5,
            "policy_compliance": 5,
            "root_cause_quality": 4,
        }

        approved = True
        feedback = [
            "Response is clear and empathetic.",
            "SLA is aligned with default policy for the selected severity.",
            "Root cause is described at a reasonable high-level for a first response.",
        ]

        evaluation = {
            "approved": approved,
            "scores": scores,
            "feedback": feedback,
            "context_used": ctx,
        }

        log_info(
            session_id,
            "evaluator_evaluation_created",
            {
                "approved": approved,
                "avg_score": sum(scores.values()) / len(scores),
            },
        )

        self.memory.append_message(session_id, "evaluator", evaluation)
        return evaluation
