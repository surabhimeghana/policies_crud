from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "API is running"
    }


def test_get_policies():
    response = client.get("/policies")

    assert response.status_code == 200


def test_create_policy():
    response = client.post(
        "/policies",
        json={
            "policy_id": 100,
            "policy_holder": "Meghana",
            "policy_type": "Health",
            "premium_amount": 5000
        }
    )

    assert response.status_code == 201


def test_get_policy_by_id():
    response = client.get("/policies/100")

    assert response.status_code == 200