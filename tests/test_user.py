from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

# Тестовые данные
users = [
    {
        'id': 1,
        'name': 'Ivan Ivanov',
        'email': 'i.i.ivanov@mail.com',
    },
    {
        'id': 2,
        'name': 'Petr Petrov',
        'email': 'p.p.petrov@mail.com',
    }
]

def test_get_existed_user():
    response = client.get("/api/v1/user", params={'email': users[0]['email']})
    assert response.status_code == 200
    assert response.json() == users[0]


def test_get_unexisted_user():
    '''Получение несуществующего пользователя'''
    # Ожидаем 404 Not Found, согласно router.get в user.py
    response = client.get("/api/v1/user", params={'email': "unknown@mail.com"})
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}

def test_create_user_with_valid_email():
    '''Создание пользователя с уникальной почтой'''
    new_user = {
        "name": "New User",
        "email": "new.user@mail.com"
    }
    # Ожидаем 201 Created, согласно router.post в user.py
    response = client.post("/api/v1/user", json=new_user)
    assert response.status_code == 201
    # Проверяем, что вернулся ID (int)
    assert isinstance(response.json(), int)

def test_create_user_with_invalid_email():
    '''Создание пользователя с почтой, которую использует другой пользователь'''
    existing_user = {
        "name": "Duplicate User",
        "email": users[0]['email'] # Используем email существующего пользователя
    }
    # Ожидаем 409 Conflict, согласно router.post в user.py
    response = client.post("/api/v1/user", json=existing_user)
    assert response.status_code == 409
    assert response.json() == {"detail": "User with this email already exists"}

def test_delete_user():
    '''Удаление пользователя'''
    email_to_delete = users[0]['email']
    # Ожидаем 204 No Content, согласно router.delete в user.py
    response = client.delete("/api/v1/user", params={'email': email_to_delete})
    assert response.status_code == 204
