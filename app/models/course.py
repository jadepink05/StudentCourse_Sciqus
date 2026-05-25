from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Course(Base):
    __tablename__ = "courses"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    course_name: Mapped[str] = mapped_column(String(150), nullable=False)
    course_code: Mapped[str] = mapped_column(String(30), unique=True, index=True, nullable=False)
    course_duration: Mapped[int] = mapped_column(Integer, nullable=False)

    students = relationship("Student", back_populates="course")
