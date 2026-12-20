from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator
from uuid import UUID


class CourseCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    teacher: str = Field(..., min_length=1, max_length=100)
    duration: int = Field(..., gt=0)

    @field_validator("title", "teacher")
    @classmethod
    def validate_not_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Поле не может содержать только пробелы")
        return value


class CourseUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=200)
    teacher: str | None = Field(None, min_length=1, max_length=100)
    duration: int | None = Field(None, gt=0)

    @field_validator("title", "teacher")
    @classmethod
    def validate_not_blank(cls, value: str | None) -> str | None:
        if value is not None and not value.strip():
            raise ValueError("Поле не может содержать только пробелы")
        return value

    @model_validator(mode='after')
    def check_at_least_one_field(self):
        if self.title is None and self.teacher is None and self.duration is None:
            raise ValueError("Хотя бы одно поле должно быть передано для обновления")
        return self


class CourseRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    title: str
    teacher: str
    duration: int


class CourseDeleteResponse(BaseModel):
    message: str
