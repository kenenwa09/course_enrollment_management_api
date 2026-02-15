from fastapi.testclient import TestClient
from app.main import app
import pytest
from app.core.db import courses
from  app.api.deps import check_user_role_admin


client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_in_memory():
    courses.clear()

def override_admin():
    return {
        "id": 1,
        "role": "admin"
    }    
    
app.dependency_overrides[check_user_role_admin] = override_admin




def test_create_course():
    response = client.post("/course/", json={
        "title": "physics",
        "code": "phy201"
    })    
    
    assert response.status_code == 201
    
    data = response.json()
    
    assert data["title"] == "physics"
    assert data["code"] == "phy201"
    
    
    
def test_get_courses():
    client.post("/course/", json={
        "title": "maths",
        "code": "mth211"
    })  
    
    
    client.post("/course/", json={
        "title": "engineering analysis",
        "code": "egr302"
    })    
    
    
    response = client.get("/course/")
    
    assert response.status_code == 200
    
    data = response.json()
    
    assert isinstance(data,list)
    assert len(data) == 2
    
    assert data[0]["title"] == "maths"
    assert data[0]["code"] == "mth211"   
    
    assert data[1]["title"] == "engineering analysis"
    assert data[1]["code"] == "egr302"
    
    
    
    
def test_get_course_by_id():
    create_course = client.post("/course/", json={
        "title": "electrical machines",
        "code": "eee361"
    })  
    
    course_id = create_course.json()["id"]
    
    response = client.get(f"/course/{course_id}")
    
    assert response.status_code == 200
    
    data = response.json()
    
    assert data["id"] == course_id
    assert data["title"] == "electrical machines"
    assert data["code"] == "eee361"
        
        
        
        
def test_update_course():
    create_course = client.post("/course/", json={
        "title": "	electromagnetic fields",
        "code": "eee381"
    })  
    
    course_id = create_course.json()["id"]
    
    update_course = client.patch(f"/course/{course_id}", json={
        "title": "electromagnetic"
    }) 
    
    assert update_course.status_code == 200
    
    data = update_course.json()
    
    assert data["id"] == course_id
    assert data["title"] == "electromagnetic"
    assert data["code"] == "eee381"
    
    
    
    
def test_delete_course():
    create_course = client.post("/course/", json={
        "title": "waves",
        "code": "eee382"
    })    
    
    course_id = create_course.json()["id"]
    
    delete_course = client.delete(f"/course/{course_id}")
    
    assert delete_course.status_code == 200
    
    assert course_id not in courses 