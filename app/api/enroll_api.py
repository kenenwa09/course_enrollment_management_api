from fastapi import HTTPException, status,APIRouter,Depends
from app.schemas.enroll import EnrollCreate, EnrollResponse,DeleteEnroll
from app.services.enroll import EnrollService, NotFoundError, ConflictError
from app.api.deps import check_user_role_student,check_user_role_admin


router = APIRouter()


@router.post("/", response_model=EnrollResponse, status_code=status.HTTP_201_CREATED)
def enroll_student(enrollment_data: EnrollCreate, current_user = Depends(check_user_role_student)):
    try:
        return EnrollService.enroll_student(
            user_id=enrollment_data.user_id, course_id=enrollment_data.course_id
        )
    except NotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except ConflictError as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))
    
    
    
    
@router.get("/", response_model= list[EnrollResponse],status_code=status.HTTP_200_OK)
def get_all_enrollments(current_user = Depends(check_user_role_admin)):
    return EnrollService.get_enrollments()  






@router.get("/student/{user_id}", response_model= list[EnrollResponse], status_code=status.HTTP_200_OK)
def get_enrollment_by_student(user_id: int):
   try:
       return EnrollService.get_enrollment_by_student(user_id)
   except NotFoundError as e:
       raise HTTPException(
           status_code=status.HTTP_404_NOT_FOUND,
           detail= str(e)
       )    
       
       
       

@router.get("/course/{course_id}", response_model= list[EnrollResponse], status_code=status.HTTP_200_OK)
def get_enrollment_by_course(course_id: int, current_user = Depends(check_user_role_admin)):
    try:
        return EnrollService.get_enrollment_by_course_service(course_id)
    except NotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail= str(e)
        )        



@router.delete("/", status_code=status.HTTP_200_OK)
def unenroll_student(data: DeleteEnroll):
    try:
        return EnrollService.unenroll_student_service(
            user_id=data.user_id,
            course_id=data.course_id
        )
    except NotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,  
            detail= str(e)
        )    

