import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_user():
    response = requests.get(f"{BASE_URL}/users/1")
    assert response.status_code == 200
    data = response.json()
    assert data['id'] == 1
    assert 'name' in data
    assert 'email' in data

def test_create_post():
    payload = {
        "title": "My Post",
        "body": "This is a test post",
        "userId": 1
    }
    response = requests.post(f"{BASE_URL}/posts", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data['title'] == "My Post"
    assert data['body'] == "This is a test post"
    assert data['userId'] == 1
    assert 'id' in data

def test_update_post():
    payload = {
        "id": 1,
        "title": "Updated Post",
        "body": "This post is updated",
        "userId": 1
    }
    response = requests.put(f"{BASE_URL}/posts/1", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data['id'] == 1
    assert data['title'] == "Updated Post"
    assert data['body'] == "This post is updated"
    assert data['userId'] == 1