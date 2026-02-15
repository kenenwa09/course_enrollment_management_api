from pydantic import BaseModel
from enum import Enum


class UserRole(str,Enum):
    ADMIN = "admin"
    USER = "student"
    
    
class UserBase(BaseModel):
    name: str
    email: str
    role: UserRole    
    
    
class UserCreate(UserBase):
    pass



class User(UserBase):
    id: int    


class UserResponse(BaseModel):
    id: int  
    name: str
    email: str
    role: UserRole   
      
  