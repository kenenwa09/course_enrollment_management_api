from fastapi import HTTPException,status,APIRouter
from app.schemas.user import UserCreate,UserResponse
from app.services.user import (
    UserService, 
    NotFoundError, 
    ConflictError,
    UnprocessableContentError
    )

router = APIRouter()


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user_data: UserCreate):
    try:
        return UserService.create_user(
            name=user_data.name,
            email=user_data.email,
            role=user_data.role
        )
    except UnprocessableContentError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail= str(e)
            )
    except ConflictError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail= str(e)
            )    





@router.get("/", response_model= list[UserResponse], status_code=status.HTTP_200_OK)
def get_users():
    return UserService.get_users()




@router.get("/{user_id}", response_model= UserResponse, status_code=status.HTTP_200_OK)
def get_user_by_id(user_id: int):
    try:
        return UserService.get_user_by_id(user_id)
    except NotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail= str(e)
            )