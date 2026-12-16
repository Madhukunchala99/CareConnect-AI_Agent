
from langgraph.graph import StateGraph, START, END

from app.agents.state import AgentState
from app.services.answer import generate_answer


def classify_query(state: AgentState):
    question = state["question"].lower()

    category = "general"
    priority = "normal"

    if any(word in question for word in [
        "appointment", "booking", "doctor"
    ]):
        category = "appointment"

    elif any(word in question for word in [
        "bill", "payment", "insurance", "refund"
    ]):
        category = "billing"

    elif any(word in question for word in [
        "timing", "department", "hospital", "address"
    ]):
        category = "hospital_information"

    return {
        "category": category,
        "priority": priority
    }


def emergency_check(state: AgentState):
    emergency_keywords = [
        "chest pain",
        "difficulty breathing",
        "can't breathe",
        "cannot breathe",
        "unconscious",
        "severe bleeding",
        "stroke",
        "seizure"
    ]

    question = state["question"].lower()

    if any(keyword in question for keyword in emergency_keywords):
        return {
            "priority": "emergency",
            "escalated": True,
            "answer": (
                "This may be a medical emergency. "
                "Please seek immediate emergency medical help. "
                "In India, call 112 or go to the nearest "
                "emergency department. Do not wait for an "
                "online response."
            )
        }

    return {"priority": state["priority"]}


def generate_response(state: AgentState):
    result = generate_answer(
        state["question"],
        chat_history=state.get("chat_history", [])
    )

    return {
        "answer": result["answer"],
        "sources": result["source"],
        "context": None
    }


def route_after_emergency(state: AgentState):
    if state["priority"] == "emergency":
        return END

    return "generate_response"


def build_graph():
    workflow = StateGraph(AgentState)

    workflow.add_node("classify_query", classify_query)
    workflow.add_node("emergency_check", emergency_check)
    workflow.add_node("generate_response", generate_response)

    workflow.add_edge(START, "classify_query")
    workflow.add_edge("classify_query", "emergency_check")

    workflow.add_conditional_edges(
        "emergency_check",
        route_after_emergency,
        {
            END: END,
            "generate_response": "generate_response"
        }
    )

    workflow.add_edge("generate_response", END)

    return workflow.compile()


healthcare_graph = build_graph()
