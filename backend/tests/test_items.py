from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_list_items_happy_path():
    response = client.get("/api/items")
    assert response.status_code == 200
    body = response.json()
    assert isinstance(body, list)
    assert body[0]["id"] == 1


def test_get_item_not_found_returns_404():
    response = client.get("/api/items/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Item not found"
