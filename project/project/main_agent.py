from typing import Any, Dict, Optional

from project.agents.planner import Planner
from project.agents.worker import Worker
from project.agents.evaluator import Evaluator
from project.tools.tools import Tools
from project.memory.session_memory import SessionMemory
from project.core.context_engineering import ContextBuilder
from project.core.observability import log_info, log_error
from project.core.a2a_protocol import (
    create_plan_message,
    create_work_result_message,
    create_eval_result_message,
)


class MainAgent:
    """
    Orchestrates Planner -> Worker -> Evaluator for a single complaint.
    """

    def __init__(self) -> None:
        self.tools = Tools()
        self.memory = SessionMemory()
        self.context_builder = ContextBuilder(self.tools, self.memory)

        self.planner = Planner(self.tools, self.memory, self.context_builder)
        self.worker = Worker(self.tools, self.memory, self.context_builder)
        self.evaluator = Evaluator(self.memory, self.context_builder)

    def _generate_session_id(self, user_input: str) -> str:
        return f"session_{abs(hash(user_input)) % 1000000}"

    def handle_message(self, user_input: str, customer_id: Optional[str] = None) -> Dict[str, Any]:
        session_id = self._generate_session_id(user_input)
        log_info(session_id, "main_agent_start", {"customer_id": customer_id})

        try:
            complaint_text = user_input.strip()
            self.memory.append_message(session_id, "user", complaint_text)

            plan = self.planner.plan(
                session_id=session_id,
                customer_id=customer_id,
                complaint_text=complaint_text,
            )
            plan_msg = create_plan_message(
                from_agent="planner",
                to_agent="worker",
                session_id=session_id,
                payload=plan,
            )

            work_result = self.worker.work(
                session_id=session_id,
                customer_id=customer_id,
                complaint_text=complaint_text,
                plan=plan_msg["payload"],
            )
            work_msg = create_work_result_message(
                from_agent="worker",
                to_agent="evaluator",
                session_id=session_id,
                payload=work_result,
            )

            evaluation = self.evaluator.evaluate(
                session_id=session_id,
                plan=plan_msg["payload"],
                work_result=work_msg["payload"],
            )
            eval_msg = create_eval_result_message(
                from_agent="evaluator",
                to_agent="main",
                session_id=session_id,
                payload=evaluation,
            )

            response_text = work_result["customer_message"]

            result: Dict[str, Any] = {
                "session_id": session_id,
                "response": response_text,
                "plan": plan_msg["payload"],
                "work_result": work_msg["payload"],
                "evaluation": eval_msg["payload"],
            }

            log_info(session_id, "main_agent_complete", {"approved": evaluation["approved"]})
            return result

        except Exception as exc:
            log_error(
                session_id,
                "main_agent_error",
                {"error": str(exc)},
            )
            return {
                "session_id": session_id,
                "response": "Sorry, something went wrong while processing your request.",
                "error": str(exc),
            }


def run_agent(user_input: str):
    agent = MainAgent()
    result = agent.handle_message(user_input)
    return result["response"]
