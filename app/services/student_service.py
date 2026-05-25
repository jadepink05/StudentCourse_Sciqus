from sqlalchemy.orm import Session, joinedload

from app.models.course import Course
from app.models.student import Student
from app.models.user import User
from app.services.auth_service import create_user
from app.services.course_service import get_course_or_none


def create_student_with_course(
    db: Session,
    username: str,
    password: str,
    full_name: str,
    email: str,
    phone: str | None,
    course_id: int,
) -> Student:
    course = get_course_or_none(db, course_id)
    if not course:
        raise ValueError("Course does not exist")

    user = create_user(db, username=username, password=password, role="STUDENT")
    student = Student(
        user_id=user.id,
        full_name=full_name,
        email=email,
        phone=phone,
        course_id=course_id,
    )
    db.add(student)
    db.flush()
    return student


def get_student_by_user_id(db: Session, user_id: int) -> Student | None:
    return (
        db.query(Student)
        .options(joinedload(Student.course), joinedload(Student.user))
        .filter(Student.user_id == user_id)
        .first()
    )


def get_student_by_id(db: Session, student_id: int) -> Student | None:
    return (
        db.query(Student)
        .options(joinedload(Student.course), joinedload(Student.user))
        .filter(Student.id == student_id)
        .first()
    )


def get_all_students(db: Session) -> list[Student]:
    return (
        db.query(Student)
        .options(joinedload(Student.course), joinedload(Student.user))
        .order_by(Student.id.desc())
        .all()
    )


def get_students_by_course(db: Session, course_id: int) -> list[Student]:
    return (
        db.query(Student)
        .options(joinedload(Student.course), joinedload(Student.user))
        .filter(Student.course_id == course_id)
        .order_by(Student.id.desc())
        .all()
    )
