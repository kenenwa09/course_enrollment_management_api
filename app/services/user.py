from app.core.db import users



class NotFoundError(Exception):
    pass

class ConflictError(Exception):
    pass



class UnprocessableContentError(Exception):
    pass

class UserService:
    
    @staticmethod
    def create_user(name: str, email: str, role: str):
        if not name:
            raise UnprocessableContentError("Name is required")
        
        if not email:
            raise UnprocessableContentError("Email is required")
        
        if not role:
            raise UnprocessableContentError("Role is required")
        
        if "@" not in email:
            raise UnprocessableContentError("email must include @")
        
        
        check_email = next((user for user in users.values() if user["email"] == email),None)
        
        if check_email:
            raise ConflictError("User already exist")
        
        
        
        
        user_id = len(users) + 1
        
        user = {
            "id": user_id,
            "name": name,
            "email": email,
            "role": role
        }
        
        users[user_id] = user
        return user
    
    
    
    
    @staticmethod
    def get_users():
        return list(users.values())
    
    
    
    
    @staticmethod
    def get_user_by_id(user_id: int):
        if user_id in users:
            return users[user_id]
        
        raise NotFoundError("User not found")