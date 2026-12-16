
from typing import TypedDict, Optional


class AgentState(TypedDict):
    session_id: str
    question: str
    category: str
    priority: str
    context: Optional[str]
    answer: str
    sources: list
    escalated: bool
    chat_history: list
