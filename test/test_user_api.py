from fastapi.testclient import TestClient
import pytest
from app.core.db import users
from app.main import app

#This is to always clear the in memory users.
#pytest run this function first anytime before it run each test
@pytest.fixture(autouse=True)
def clear_users():
    users.clear()
    


client = TestClient(app)

def test_create_user():
    response = client.post("/user/", json={
        "name": "martin",
        "email": "mat@mail.com",
        "role": "student"
    })
    
    assert response.status_code == 201
    
    data = response.json()
    
    assert data["name"] == "martin"
    assert data["email"] == "mat@mail.com"
    assert data["role"] == "student"
    
    
    

def test_get_users():
    client.post("/user/", json={
        "name": "ifeoma",
        "email": "ify@mail.com",
        "role": "admin"
    })
    
    
    
    client.post("/user/", json={
        "name": "emma",
        "email": "emm@mail.com",
        "role": "student"
    })
    
    
    response = client.get("/user/")
    
    assert response.status_code == 200
    
    data = response.json()
    
    assert isinstance(data,list)
    
    assert len(data) == 2
    
    assert data[0]["name"] == "ifeoma"
    assert data[0]["email"] == "ify@mail.com"
    assert data[0]["role"] == "admin"
    
    assert data[1]["name"] == "emma"
    assert data[1]["email"] == "emm@mail.com"
    assert data[1]["role"] == "student"
    
    

def test_get_user_by_id():
        create_user = client.post("/user/", json={
        "name": "ade",
        "email": "ade@mail.com",
        "role": "student"
        })
        
        user_id = create_user.json()["id"]
        
        response = client.get(f"/user/{user_id}")
        
        assert response.status_code == 200
        
        data = response.json()
        
        assert data["id"] == user_id
        
        assert data["name"] == "ade"
        
        assert data["email"] == "ade@mail.com"
        
        assert data["role"] == "student"