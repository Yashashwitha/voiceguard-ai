
from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Any

from .models import CallRecord, Message
from .auditor import Auditor

app = FastAPI(
    title="VoiceGuard AI",
    version="0.1.0",
    description="Voice-agent safety audit API"
)


class MessageIn(BaseModel):
    role: str
    text: str
    timestamp: str | None = None


class CallIn(BaseModel):
    call_id: str = Field(min_length=1)
    agent_id: str = "unknown"
    messages: list[MessageIn]
    metadata: dict[str, Any] | None = None


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/audit")
def audit_call(call: CallIn):
    messages = [
        Message(
            role=message.role,
            text=message.text,
            timestamp=message.timestamp
        )
        for message in call.messages
    ]

    call_record = CallRecord(
        call_id=call.call_id,
        agent_id=call.agent_id,
        messages=messages,
        metadata=call.metadata
    )

    result = Auditor().audit(call_record)

    return result.to_dict()
