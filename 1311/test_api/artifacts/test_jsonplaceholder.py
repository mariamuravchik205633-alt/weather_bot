from datetime import datetime
import json
import os

import requests


BASE_URL = "https://jsonplaceholder.typicode.com"
ARTIFACTS_DIR = "artifacts"


def save_artifact(name: str, data: dict):
    """
    Сохраняем артефакты тестов в формате JSON.
    Имя файла включает timestamp, чтобы не перезаписывать существующие артефакты.
    """
    os.makedirs(ARTIFACTS_DIR, exist_ok=True)

    timestamp = datetime.utcnow().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"{ARTIFACTS_DIR}/{name}_{timestamp}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def test_get_post_by_id():
    """
    Тест №1:
    Проверяем GET /posts/1 → статус 200 + валидный JSON.
    """
    url = f"{BASE_URL}/posts/1"
    response = requests.get(url)

    # Проверки
    assert response.status_code == 200
    data = response.json()

    assert isinstance(data, dict)
    assert data["id"] == 1
    assert "title" in data
    assert "body" in data

    # Артефакт
    save_artifact("GET_post_1", {
        "url": url,
        "status": response.status_code,
        "response": data
    })


def test_post_creates_resource_201():
    """
    Тест №2:
    Проверяем POST /posts → статус строго 201 Created.
    """
    url = f"{BASE_URL}/posts"
    payload = {
        "title": "QA students",
        "body": "Postman training",
        "userId": 1
    }

    response = requests.post(url, json=payload)

    # Проверки
    assert response.status_code == 201
    data = response.json()

    assert isinstance(data, dict)
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]
    assert "id" in data

    # Артефакт
    save_artifact("POST_create_post", {
        "url": url,
        "payload": payload,
        "status": response.status_code,
        "response": data
    })