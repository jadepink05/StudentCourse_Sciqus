from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.schemas.course import CourseRead


class StudentBase(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=120)
    email: EmailStr
    phone: str | None = Field(default=None, min_length=7, max_length=20)
    course_id: int


class StudentCreate(StudentBase):
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=6, max_length=128)


class StudentUpdate(BaseModel):
    full_name: str | None = Field(default=None, min_length=2, max_length=120)
    email: EmailStr | None = None
    phone: str | None = Field(default=None, min_length=7, max_length=20)
    course_id: int | None = None


class StudentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    full_name: str
    email: EmailStr
    phone: str | None = None
    course: CourseRead
    username: str | None = None
    role: str | None = None


class StudentSelfRead(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    phone: str | None = None
    course: CourseRead
    username: str
    role: str
