def test_list_mcqs(client: TestClient):
    response = client.get("/mcqs/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)