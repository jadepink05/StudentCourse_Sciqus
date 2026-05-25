from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.student import Student
from app.models.user import User
from app.routers.deps import get_current_user, require_admin
from app.schemas.student import StudentCreate, StudentRead, StudentSelfRead, StudentUpdate
from app.services.student_service import (
    create_student_with_course,
    get_all_students,
    get_student_by_id,
    get_student_by_user_id,
    get_students_by_course,
)

router = APIRouter(prefix="/students", tags=["Students"])


def serialize_student(student: Student) -> dict:
    return {
        "id": student.id,
        "full_name": student.full_name,
        "email": student.email,
        "phone": student.phone,
        "username": student.user.username if student.user else None,
        "role": student.user.role if student.user else None,
        "course": {
            "id": student.course.id,
            "course_name": student.course.course_name,
            "course_code": student.course.course_code,
            "course_duration": student.course.course_duration,
        },
    }


@router.post("", response_model=StudentRead, dependencies=[Depends(require_admin)])
def create_student(payload: StudentCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.username == payload.username).first()
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Username already exists")

    existing_email = db.query(Student).filter(Student.email == payload.email).first()
    if existing_email:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already exists")

    try:
        student = create_student_with_course(
            db=db,
            username=payload.username,
            password=payload.password,
            full_name=payload.full_name,
            email=payload.email,
            phone=payload.phone,
            course_id=payload.course_id,
        )
        db.commit()
        db.refresh(student)
        return student
    except ValueError as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Could not create student")


@router.get("", response_model=list[StudentRead], dependencies=[Depends(require_admin)])
def list_students(db: Session = Depends(get_db)):
    return get_all_students(db)


@router.get("/{student_id}", response_model=StudentRead, dependencies=[Depends(require_admin)])
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = get_student_by_id(db, student_id)
    if not student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")
    return student


@router.get("/course/{course_id}", response_model=list[StudentRead], dependencies=[Depends(require_admin)])
def list_students_by_course(course_id: int, db: Session = Depends(get_db)):
    return get_students_by_course(db, course_id)


@router.put("/{student_id}", response_model=StudentRead, dependencies=[Depends(require_admin)])
def update_student(student_id: int, payload: StudentUpdate, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")

    if payload.course_id is not None:
        from app.models.course import Course
        course = db.query(Course).filter(Course.id == payload.course_id).first()
        if not course:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Course does not exist")
        student.course_id = payload.course_id

    if payload.email and payload.email != student.email:
        duplicate = db.query(Student).filter(Student.email == payload.email).first()
        if duplicate:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already exists")

    for key, value in payload.model_dump(exclude_unset=True, exclude={"course_id"}).items():
        setattr(student, key, value)

    db.commit()
    db.refresh(student)
    return student


@router.delete("/{student_id}", dependencies=[Depends(require_admin)])
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")

    db.delete(student)
    db.commit()
    return {"message": "Student deleted successfully"}


@router.get("/me/profile", response_model=StudentSelfRead)
def my_profile(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if current_user.role != "STUDENT":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Student access required")

    student = get_student_by_user_id(db, current_user.id)
    if not student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student profile not found")
    return {
        "id": student.id,
        "full_name": student.full_name,
        "email": student.email,
        "phone": student.phone,
        "username": student.user.username,
        "role": student.user.role,
        "course": {
            "id": student.course.id,
            "course_name": student.course.course_name,
            "course_code": student.course.course_code,
            "course_duration": student.course.course_duration,
        },
    }


@router.get("/me/course")
def my_course(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if current_user.role != "STUDENT":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Student access required")

    student = get_student_by_user_id(db, current_user.id)
    if not student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student profile not found")
    return {
        "student": student.full_name,
        "course": {
            "id": student.course.id,
            "course_name": student.course.course_name,
            "course_code": student.course.course_code,
            "course_duration": student.course.course_duration,
        },
    }
