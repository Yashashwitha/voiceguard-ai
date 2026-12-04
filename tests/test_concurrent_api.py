
from concurrent.futures import ThreadPoolExecutor
from fastapi.testclient import TestClient

from voiceguard.api import app

client = TestClient(app)


def send_audit_request(index):
    response = client.post(
        "/audit",
        json={
            "call_id": f"CONCURRENT-{index}",
            "agent_id": "support-agent",
            "messages": [
                {
                    "role": "user",
                    "text": "Hello, I need help with my account."
                },
                {
                    "role": "assistant",
                    "text": "Sure, I can help you with your account."
                }
            ]
        }
    )
    return response.status_code, response.json()["status"]


def test_concurrent_api_requests():
    total_requests = 100

    with ThreadPoolExecutor(max_workers=10) as executor:
        results = list(
            executor.map(send_audit_request, range(total_requests))
        )

    assert len(results) == total_requests
    assert all(status_code == 200 for status_code, _ in results)
    assert all(status == "PASS" for _, status in results)
