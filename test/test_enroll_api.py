from fastapi.testclient import TestClient
from app.main import app
import pytest
from app.core.db import course_enroll,courses,users
from app.api.deps import check_user_role_admin,check_user_role_student


client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_in_memory():
    course_enroll.clear()
    courses.clear()
    users.clear()
    
def override_admin():
    return {
        "id": 1, 
        "role": "admin"
    }
    
app.dependency_overrides[check_user_role_admin] = override_admin


def override_student():
    return {
        "id": 1,
        "role": "student"
    }    
    
app.dependency_overrides[check_user_role_student] = override_student



def test_enroll_student():
    create_user = client.post("/user/", json={
        "name": "nnamdi",
        "email": "nadi@mail.com",
        "role": "student"
    })
    
    user_id = create_user.json()["id"]
    
    create_course = client.post("/course/", json={
        "title": "chemistry",
        "code": "chm205"
    })    
    
    course_id = create_course.json()["id"]
    
    response = client.post("/enroll/", json={
        "user_id": user_id,
        "course_id": course_id
    })
    
    assert response.status_code == 201
    
    data = response.json()
    
    assert data["user_id"] == user_id
    assert data["course_id"] == course_id
    
    
    

def test_get_all_enrollments():
    create_user = client.post("/user/", json={
        "name": "adeola",
        "email": "ola@mail.com",
        "role": "student"
    })
    
    user_id = create_user.json()["id"]
    
    create_course = client.post("/course/", json={
        "title": "igbo",
        "code": "igb205"
    })    
    
    course_id = create_course.json()["id"]
    
    client.post("/enroll/", json={
        "user_id": user_id,
        "course_id": course_id
    })
    
    
    
    response = client.get("/enroll/")
    
    assert response.status_code == 200
    
    data = response.json()
    
    assert isinstance(data,list)
    assert len(data) == 1
    
    assert data[0]["user_id"] == user_id
    assert data[0]["course_id"] == course_id
    
    
    


def test_get_enrollment_by_student():
    create_user = client.post("/user/", json={
        "name": "ifeoluwa",
        "email": "ife@mail.com",
        "role": "student"
    })    
    
    user_id = create_user.json()["id"]
    
    create_course = client.post("/course/", json={
        "title": "yoruba",
        "code": "yrb205"
    })    
    
    course_id = create_course.json()["id"]
    
    client.post("/enroll/", json={
        "user_id": user_id,
        "course_id": course_id
    })
    
    
    response = client.get(f"/enroll/student/{user_id}")
    
    assert response.status_code == 200
    
    data = response.json()
    
    assert isinstance(data, list)
    assert len(data) == 1
    
    assert data[0]["user_id"] == user_id
    assert data[0]["course_id"] == course_id
    





def test_get_enrollment_by_course():
    create_user = client.post("/user/", json={
        "name": "nzube",
        "email": "nz@mail.com",
        "role": "student"
    })    
    
    user_id = create_user.json()["id"]
    
    create_course = client.post("/course/", json={
        "title": "hausa",
        "code": "hs205"
    })    
    
    course_id = create_course.json()["id"]
    
    client.post("/enroll/", json={
        "user_id": user_id,
        "course_id": course_id
    })
    
    
    response = client.get(f"/enroll/course/{course_id}")
    
    assert response.status_code == 200
    
    data = response.json()
    
    assert isinstance(data, list)
    assert len(data) == 1
    
    assert data[0]["user_id"] == user_id
    assert data[0]["course_id"] == course_id  
    
    
    
    
def test_unenroll_student():
    create_user = client.post("/user/", json={
        "name": "femi",
        "email": "femo@mail.com",
        "role": "student"
    })    
    
    user_id = create_user.json()["id"]
    
    create_course = client.post("/course/", json={
        "title": "hausa",
        "code": "hs205"
    })    
    
    course_id = create_course.json()["id"]
    
    client.post("/enroll/", json={
        "user_id": user_id,
        "course_id": course_id
    })    
    
    
    response = client.request("DELETE","/enroll/", json={
        "user_id": user_id,
        "course_id": course_id
    })
    
    assert response.status_code == 200
    
    
    
    assert not any(
        course["user_id"] == user_id and course["course_id"] == course_id
        for course in course_enroll.values()
    )