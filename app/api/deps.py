from fastapi import HTTPException,status
from app.services.user import UserService,NotFoundError
from app.schemas.user import UserRole,User


def check_user_role_admin(user_id: int):
    try:
        user: User = UserService.get_user_by_id(user_id)
    except NotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail= str(e)
        )    
    
        
    if not user["role"] == UserRole.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail= "You don't have the permisson to perform this action"
        )  
        
        
        
    return user    
        
        
        
def check_user_role_student(user_id: int):
    try:
        user: User = UserService.get_user_by_id(user_id)
    except NotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail= str(e)
        )   
        
    if not user ["role"] == UserRole.USER:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail= "You don't have the permisson to perform this action"
        )          