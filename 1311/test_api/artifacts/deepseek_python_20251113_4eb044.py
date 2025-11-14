from datetime import datetime
import json
import os
import pytest
import requests


BASE_URL = "https://jsonplaceholder.typicode.com"
ARTIFACTS_DIR = "artifacts"


def save_artifact(name: str, data: dict):
    """
    Сохраняем артефакты тестов в формате JSON.
    Имя файла включает timestamp, чтобы не перезаписывать существующие артефакты.
    """
    os.makedirs(ARTIFACTS_DIR, exist_ok=True)

    timestamp = datetime.utcnow().strftime("%Y-%m-%d_%H-%M-%S-%f")[:-3]
    filename = f"{ARTIFACTS_DIR}/{name}_{timestamp}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"✅ Артефакт сохранен: {filename}")


class TestJSONPlaceholderAPI:
    """Тесты для JSONPlaceholder API"""

    def test_get_post_by_id(self):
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
        assert "userId" in data

        # Артефакт
        save_artifact("GET_post_1", {
            "test_name": "test_get_post_by_id",
            "url": url,
            "status_code": response.status_code,
            "headers": dict(response.headers),
            "response": data
        })

    def test_get_all_posts(self):
        """
        Тест №2:
        Проверяем GET /posts → статус 200 + список постов.
        """
        url = f"{BASE_URL}/posts"
        response = requests.get(url)

        # Проверки
        assert response.status_code == 200
        data = response.json()

        assert isinstance(data, list)
        assert len(data) > 0
        
        # Проверяем структуру первого элемента
        first_post = data[0]
        assert "id" in first_post
        assert "title" in first_post
        assert "body" in first_post
        assert "userId" in first_post

        # Артефакт
        save_artifact("GET_all_posts", {
            "test_name": "test_get_all_posts",
            "url": url,
            "status_code": response.status_code,
            "response_count": len(data),
            "response_sample": data[:3]  # Сохраняем только первые 3 поста для примера
        })

    def test_get_comments_for_post(self):
        """
        Тест №3:
        Проверяем GET /posts/1/comments → статус 200 + список комментариев.
        """
        url = f"{BASE_URL}/posts/1/comments"
        response = requests.get(url)

        # Проверки
        assert response.status_code == 200
        data = response.json()

        assert isinstance(data, list)
        if data:  # Если есть комментарии
            first_comment = data[0]
            assert "postId" in first_comment
            assert first_comment["postId"] == 1
            assert "email" in first_comment
            assert "body" in first_comment

        # Артефакт
        save_artifact("GET_post_comments", {
            "test_name": "test_get_comments_for_post",
            "url": url,
            "status_code": response.status_code,
            "comments_count": len(data),
            "response": data
        })

    def test_post_creates_resource(self):
        """
        Тест №4:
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
            "test_name": "test_post_creates_resource",
            "url": url,
            "payload": payload,
            "status_code": response.status_code,
            "response": data
        })

    def test_create_comment(self):
        """
        Тест №5:
        Проверяем POST /comments → создание комментария.
        """
        url = f"{BASE_URL}/comments"
        payload = {
            "postId": 1,
            "name": "Test Comment",
            "email": "test@example.com",
            "body": "This is a test comment for API testing"
        }

        response = requests.post(url, json=payload)

        # Проверки
        assert response.status_code == 201
        data = response.json()

        assert isinstance(data, dict)
        assert data["name"] == payload["name"]
        assert data["email"] == payload["email"]
        assert data["body"] == payload["body"]
        assert data["postId"] == payload["postId"]
        assert "id" in data

        # Артефакт
        save_artifact("POST_create_comment", {
            "test_name": "test_create_comment",
            "url": url,
            "payload": payload,
            "status_code": response.status_code,
            "response": data
        })

    def test_get_nonexistent_post(self):
        """
        Тест №6:
        Проверяем GET /posts/9999 → обработка несуществующего ресурса.
        """
        url = f"{BASE_URL}/posts/9999"
        response = requests.get(url)

        # JSONPlaceholder возвращает 200 с пустым объектом для несуществующих постов
        assert response.status_code == 200
        data = response.json()
        
        # Проверяем что это пустой объект
        assert data == {}

        # Артефакт
        save_artifact("GET_nonexistent_post", {
            "test_name": "test_get_nonexistent_post",
            "url": url,
            "status_code": response.status_code,
            "response": data
        })

    def test_create_post_with_special_characters(self):
        """
        Тест №7:
        Проверяем POST /posts с специальными символами.
        """
        url = f"{BASE_URL}/posts"
        payload = {
            "title": "Специальные символы: ñáéíóú 测试 🚀",
            "body": "Тестовое тело с разными символами: 123!@#$%",
            "userId": 1
        }

        response = requests.post(url, json=payload)

        # Проверки
        assert response.status_code == 201
        data = response.json()

        assert data["title"] == payload["title"]
        assert data["body"] == payload["body"]

        # Артефакт
        save_artifact("POST_special_chars", {
            "test_name": "test_create_post_with_special_characters",
            "url": url,
            "payload": payload,
            "status_code": response.status_code,
            "response": data
        })


def test_get_user_information():
    """
    Тест №8 (вне класса):
    Проверяем GET /users/1 → информацию о пользователе.
    """
    url = f"{BASE_URL}/users/1"
    response = requests.get(url)

    # Проверки
    assert response.status_code == 200
    data = response.json()

    assert isinstance(data, dict)
    assert data["id"] == 1
    assert "name" in data
    assert "email" in data
    assert "address" in data

    # Артефакт
    save_artifact("GET_user_1", {
        "test_name": "test_get_user_information",
        "url": url,
        "status_code": response.status_code,
        "response": data
    })


if __name__ == "__main__":
    # Запуск тестов через pytest
    pytest.main([__file__, "-v", "-s"])