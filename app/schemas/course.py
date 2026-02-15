from pydantic import BaseModel
from typing import Optional


class Coursecreate(BaseModel):
    title: str
    code: str
    
    


class CourseUpdate(BaseModel):
    title: Optional[str] = None 
    code: Optional[str] = None

    
    
class CourseResponse(BaseModel):
    id: int
    title: str
    code: str    
    
    
    