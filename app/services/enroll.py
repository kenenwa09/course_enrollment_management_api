from app.core.db import users, courses, course_enroll


class NotFoundError(Exception):
    pass


class ConflictError(Exception):
    pass


class UnprocessableContentError(Exception):
    pass


class EnrollService:

    @staticmethod
    def enroll_student(user_id: int, course_id: int):
        user = users.get(user_id)
        if not user:
            raise NotFoundError("User not found")

        course = courses.get(course_id)
        if not course:
            raise NotFoundError("Course not found")

        user_id_check = next(
            (
                c
                for c in course_enroll.values()
                if c["user_id"] == user_id and c["course_id"] == course_id
            ),
            None,
        )

        if user_id_check:
            raise ConflictError("You can't register this course twice")

        enroll_id = len(course_enroll) + 1

        new_enroll = {"id": enroll_id, "user_id": user_id, "course_id": course_id}

        course_enroll[enroll_id] = new_enroll
        return new_enroll

   

    @staticmethod
    def unenroll_student_service(user_id: int, course_id: int):
        user_enrollment = next(
            (
                key
                for key, value in course_enroll.items()
                if value["user_id"] == user_id and value["course_id"] == course_id
            ),
            None,
        )

        if user_enrollment is None:
            raise NotFoundError("Enrollment not found")

        del course_enroll[user_enrollment]
        
        

        

    @staticmethod
    def get_enrollment_by_student(user_id: int):
        enrollments = [value for  value in course_enroll.values() if value["user_id"] == user_id]
        
        if not enrollments:
            raise NotFoundError("Enrollment not found") 
        
        return enrollments 
    
    
    
    
    
    @staticmethod
    def get_enrollment_by_course_service(course_id: int):
        enrollment = [value for value in course_enroll.values() if value["course_id"] == course_id]
        
        if not enrollment:
            raise NotFoundError("Enrollment not found")
        
        return enrollment
    
    
    
    
    
    @staticmethod
    def get_enrollments():
        return list(course_enroll.values())  