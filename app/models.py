
from pydantic import BaseModel, Field
from typing import Optional


class PatientQuery(BaseModel):
    """Structure for incoming patient questions."""

    session_id: str = Field(
        ...,
        description="Unique conversation session ID"
    )

    message: str = Field(
        ...,
        min_length=2,
        max_length=2000,
        description="Patient's question"
    )


class AgentResponse(BaseModel):
    """Structure for the agent's response."""

    session_id: str
    response: str
    category: str
    priority: str
    escalated: bool = False
    sources: Optional[list[str]] = None
    latency_ms: float
