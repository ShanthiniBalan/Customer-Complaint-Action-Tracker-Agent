from typing import Any, Dict


def create_message(
    message_type: str,
    from_agent: str,
    to_agent: str,
    session_id: str,
    payload: Dict[str, Any],
) -> Dict[str, Any]:
    return {
        "type": message_type,
        "from": from_agent,
        "to": to_agent,
        "session_id": session_id,
        "payload": payload,
    }


def create_plan_message(from_agent: str, to_agent: str, session_id: str, payload: Dict[str, Any]) -> Dict[str, Any]:
    return create_message("PLAN", from_agent, to_agent, session_id, payload)


def create_work_result_message(from_agent: str, to_agent: str, session_id: str, payload: Dict[str, Any]) -> Dict[str, Any]:
    return create_message("WORK_RESULT", from_agent, to_agent, session_id, payload)


def create_eval_result_message(from_agent: str, to_agent: str, session_id: str, payload: Dict[str, Any]) -> Dict[str, Any]:
    return create_message("EVAL_RESULT", from_agent, to_agent, session_id, payload)
