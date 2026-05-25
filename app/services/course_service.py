from sqlalchemy.orm import Session

from app.models.course import Course


def get_course_or_none(db: Session, course_id: int) -> Course | None:
    return db.query(Course).filter(Course.id == course_id).first()
