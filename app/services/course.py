from app.core.db import courses
from typing import Optional


class NotFoundError(Exception):
    pass


class ConflictError(Exception):
    pass


class UnprocessableContentError(Exception):
    pass


class CourseService:

    @staticmethod
    def create_course(title: str, code: str):
        if not title:
            raise UnprocessableContentError("Title is required")

        if not code:
            raise UnprocessableContentError("Code is required")

        title_check = next((c for c in courses.values() if c["title"] == title), None)

        code_check = next((c for c in courses.values() if c["code"] == code), None)

        if title_check:
            raise ConflictError("Course already exists")

        if code_check:
            raise ConflictError("Course already exists")

        course_id = len(courses) + 1

        course = {"id": course_id, "title": title, "code": code}

        courses[course_id] = course
        return course

    @staticmethod
    def get_courses():
        return list(courses.values())

    @staticmethod
    def get_course_by_id(course_id: int):
        course = courses.get(course_id)
        if not course:
            raise NotFoundError("Course not found")

        return courses[course_id]

    @staticmethod
    def update_course(
        course_id: int, title: Optional[str] = None, code: Optional[str] = None
    ):
        course = courses.get(course_id)
        if not course:
            raise NotFoundError("Course not found")

        if title is not None:
            course["title"] = title

        if code is not None:
            course["code"] = code

        return course

    @staticmethod
    def delete_course(course_id: int):
        if course_id not in courses:
            raise NotFoundError("Course not found")
        del courses[course_id]
