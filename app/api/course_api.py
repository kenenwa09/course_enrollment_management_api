from fastapi import HTTPException,status,APIRouter,Depends
from app.api.deps import check_user_role_admin
from app.schemas.course import (
    Coursecreate,
    CourseResponse,
    CourseUpdate
    )
from app.services.course import (
    CourseService,
    NotFoundError,
    ConflictError,
    UnprocessableContentError
    )



router = APIRouter()



@router.post("/", response_model= CourseResponse, status_code=status.HTTP_201_CREATED)
def create_course(course_data: Coursecreate, current_user = Depends(check_user_role_admin)):
    try:
        return CourseService.create_course(
            title=course_data.title,
            code=course_data.code
        )
    except UnprocessableContentError as e:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail= str(e))
    except ConflictError as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail= str(e))
   






@router.get("/", response_model= list[CourseResponse], status_code=status.HTTP_200_OK)
def get_courses():
    return CourseService.get_courses()






@router.get("/{course_id}", response_model= CourseResponse, status_code=status.HTTP_200_OK)
def get_course_by_id(course_id: int):
    try:
        return CourseService.get_course_by_id(course_id)
    except NotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= str(e))   





@router.patch("/{course_id}", response_model= CourseResponse, status_code=status.HTTP_200_OK)
def update_course(course_id: int, update_data: CourseUpdate, current_user = Depends(check_user_role_admin)):
    try:
        return CourseService.update_course(
            course_id,
            title=update_data.title,
            code=update_data.code
        )     
    except NotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= str(e))    





@router.delete("/{course_id}", status_code=status.HTTP_200_OK)
def delete_course(course_id: int, current_user = Depends(check_user_role_admin)):
    try:
        return CourseService.delete_course(course_id)
    except NotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= str(e))
    