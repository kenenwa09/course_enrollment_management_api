from pydantic import BaseModel


class EnrollCreate(BaseModel):
    user_id: int
    course_id: int
    
    
class EnrollResponse(EnrollCreate):
    id: int   
    
    
    
class DeleteEnroll(EnrollCreate):
    pass


     