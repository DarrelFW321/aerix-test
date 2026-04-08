from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_create_task():
    response = client.post("/tasks/", json={"title": "Test Task", "description": "This is a test task.", "completed": False})
    assert response.status_code == 200
    assert response.json()["title"] == "Test Task"
    assert "id" in response.json()

def test_read_tasks():
    client.post("/tasks/", json={"title": "Task 1", "description": "Desc 1", "completed": False})
    client.post("/tasks/", json={"title": "Task 2", "description": "Desc 2", "completed": True})
    response = client.get("/tasks/")
    assert response.status_code == 200
    assert len(response.json()) >= 2

def test_read_single_task():
    post_response = client.post("/tasks/", json={"title": "Single Task", "description": "Description for single task", "completed": False})
    task_id = post_response.json()["id"]
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json()["title"] == "Single Task"

def test_read_nonexistent_task():
    response = client.get("/tasks/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}

def test_update_task():
    post_response = client.post("/tasks/", json={"title": "Task to Update", "description": "Original description", "completed": False})
    task_id = post_response.json()["id"]
    update_data = {"title": "Updated Task", "description": "New description", "completed": True}
    response = client.put(f"/tasks/{task_id}", json=update_data)
    assert response.status_code == 200
    assert response.json()["title"] == "Updated Task"
    assert response.json()["completed"] == True

def test_update_nonexistent_task():
    response = client.put("/tasks/999", json={"title": "Nonexistent", "description": "", "completed": False})
    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}

def test_delete_task():
    post_response = client.post("/tasks/", json={"title": "Task to Delete", "description": "", "completed": False})
    task_id = post_response.json()["id"]
    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json() == {"message": "Task deleted successfully"}

def test_delete_nonexistent_task():
    response = client.delete("/tasks/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}