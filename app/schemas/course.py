from pydantic import BaseModel, ConfigDict, Field


class CourseBase(BaseModel):
    course_name: str = Field(..., min_length=2, max_length=150)
    course_code: str = Field(..., min_length=2, max_length=30)
    course_duration: int = Field(..., gt=0)


class CourseCreate(CourseBase):
    pass


class CourseUpdate(BaseModel):
    course_name: str | None = Field(default=None, min_length=2, max_length=150)
    course_code: str | None = Field(default=None, min_length=2, max_length=30)
    course_duration: int | None = Field(default=None, gt=0)


class CourseRead(CourseBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
