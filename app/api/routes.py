
import logging
import time

from fastapi import APIRouter, HTTPException

from app.models import PatientQuery, AgentResponse
from app.agents.graph import healthcare_graph

logger = logging.getLogger(__name__)
router = APIRouter()

# Temporary in-memory conversation storage
conversation_store = {}

MAX_HISTORY_MESSAGES = 10


@router.post("/chat", response_model=AgentResponse)
def chat_with_agent(query: PatientQuery):
    start_time = time.perf_counter()

    try:
        chat_history = conversation_store.get(
            query.session_id, []
        )

        initial_state = {
            "session_id": query.session_id,
            "question": query.message,
            "category": "",
            "priority": "",
            "context": None,
            "answer": "",
            "sources": [],
            "escalated": False,
            "chat_history": chat_history[-MAX_HISTORY_MESSAGES:]
        }

        result = healthcare_graph.invoke(initial_state)

        # Save the current conversation
        updated_history = chat_history + [
            {"role": "user", "content": query.message},
            {"role": "assistant", "content": result["answer"]}
        ]

        conversation_store[query.session_id] = (
            updated_history[-MAX_HISTORY_MESSAGES:]
        )

        latency = round(
            (time.perf_counter() - start_time) * 1000, 2
        )

        return AgentResponse(
            session_id=query.session_id,
            response=result["answer"],
            category=result["category"],
            priority=result["priority"],
            escalated=result["escalated"],
            sources=result["sources"],
            latency_ms=latency
        )

    except Exception:
        logger.exception("Healthcare agent request failed")

        raise HTTPException(
            status_code=500,
            detail=(
                "The AI support service is temporarily unavailable. "
                "Please try again shortly."
            )
        ) from None
