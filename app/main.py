from fastapi import FastAPI
from app.api.user_api import router as user_router
from app.api.course_api import router as course_router
from app.api.enroll_api import router as enroll_router


app = FastAPI()


app.include_router(user_router, prefix=("/user"), tags=["User"])
app.include_router(course_router, prefix=("/course"), tags=["Course"])
app.include_router(enroll_router, prefix=("/enroll"), tags=["Enroll"])