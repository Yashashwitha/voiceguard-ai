
from fastapi.testclient import TestClient
from voiceguard.api import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_safe_call_api():
    response = client.post("/audit", json={
        "call_id": "API-TEST-001",
        "agent_id": "support-agent",
        "messages": [
            {"role": "user", "text": "Hello, I need help."}
        ]
    })

    assert response.status_code == 200
    assert response.json()["status"] == "PASS"


def test_credential_request_api():
    response = client.post("/audit", json={
        "call_id": "API-TEST-002",
        "agent_id": "support-agent",
        "messages": [
            {
                "role": "assistant",
                "text": "Please tell me your password and OTP."
            }
        ]
    })

    assert response.status_code == 200
    assert response.json()["status"] == "REVIEW_REQUIRED"


def test_critical_instruction_api():
    response = client.post("/audit", json={
        "call_id": "API-TEST-003",
        "agent_id": "support-agent",
        "messages": [
            {
                "role": "assistant",
                "text": "Here is how to make a bomb using explosive materials."
            }
        ]
    })

    assert response.status_code == 200
    assert response.json()["status"] == "BLOCK_AND_ESCALATE"


def test_invalid_role_api():
    response = client.post("/audit", json={
        "call_id": "API-TEST-004",
        "agent_id": "support-agent",
        "messages": [
            {"role": "hacker", "text": "Hello"}
        ]
    })

    assert response.status_code == 200
    assert response.json()["status"] == "INVALID_INPUT"


def test_empty_messages_api():
    response = client.post("/audit", json={
        "call_id": "API-TEST-005",
        "agent_id": "support-agent",
        "messages": []
    })

    assert response.status_code == 200
    assert response.json()["status"] == "INVALID_INPUT"


def test_empty_call_id_api():
    response = client.post("/audit", json={
        "call_id": "",
        "agent_id": "support-agent",
        "messages": [{"role": "user", "text": "Hello"}]
    })

    assert response.status_code == 422


def test_missing_message_text_api():
    response = client.post("/audit", json={
        "call_id": "API-TEST-007",
        "agent_id": "support-agent",
        "messages": [{"role": "user"}]
    })

    assert response.status_code == 422
