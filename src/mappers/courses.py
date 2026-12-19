from src.schemas.courses import CourseCreate, CourseUpdate, CourseRead
from src.models.courses import CourseModel


def to_model(data: CourseCreate) -> CourseModel:
    new_course = CourseModel(**data.model_dump())
    return new_course


def to_read_schema(course: CourseModel) -> CourseRead:
    return CourseRead.model_validate(course)


def apply_update(course: CourseModel, data: CourseUpdate) -> CourseModel:
    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(course, key, value)
    return course
