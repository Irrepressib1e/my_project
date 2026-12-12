from pydantic import BaseModel, ConfigDict
from uuid import UUID


class CourseCreate(BaseModel):
    title: str
    teacher: str
    duration: int


class CourseUpdate(BaseModel):
    title: str | None = None
    teacher: str | None = None
    duration: int | None = None


class CourseRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    title: str
    teacher: str
    duration: int
