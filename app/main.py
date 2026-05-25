from fastapi import FastAPI

from app.database import Base, engine
from app.models import course, student, user  # noqa: F401
from app.routers.auth import router as auth_router
from app.routers.courses import router as course_router
from app.routers.students import router as student_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Student and Course Management API",
    version="1.0.0",
    description="Backend system for managing students and courses with role-based access control.",
)

app.include_router(auth_router)
app.include_router(course_router)
app.include_router(student_router)


@app.get("/")
def root():
    return {
        "message": "Student and Course Management API is running",
        "docs": "/docs",
        "redoc": "/redoc",
    }
