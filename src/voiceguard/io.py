import json
from pathlib import Path
from .models import CallRecord, Message

def load_calls(path: str | Path) -> list[CallRecord]:
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(raw, list):
        raise ValueError("Input JSON must be a list of call records")
    calls = []
    for item in raw:
        messages = [Message(**m) for m in item.get("messages", [])]
        calls.append(CallRecord(call_id=str(item.get("call_id", "")),
                                agent_id=str(item.get("agent_id", "unknown")),
                                messages=messages, metadata=item.get("metadata")))
    return calls
