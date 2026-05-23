from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_check_writing_demo_mode():
    payload = {
        "question": "Some people think technology makes life easier. To what extent do you agree?",
        "essay": "Nowadays, technology is used in many parts of life. I believe it makes life easier because people can communicate faster and complete tasks more quickly. For example, students can study online and workers can send documents immediately. However, people should also use technology carefully because it can reduce face to face communication. Overall, I agree that technology has many benefits, but people should balance it with real human interaction."
    }
    response = client.post("/api/check", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "overall_band" in data
    assert "summary" in data
