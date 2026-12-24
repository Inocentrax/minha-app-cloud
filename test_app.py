from app import app

def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200

    dados = response.get_json()

    assert dados["status"] == "ok"
    assert dados["aluno_id"] == "aluno-1289"
