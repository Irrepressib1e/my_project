from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.mappers.courses import to_model, apply_update
from src.models.courses import CourseModel
from src.schemas.courses import CourseCreate, CourseUpdate
from uuid import UUID


class CourseRepo:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, data: CourseCreate) -> CourseModel:
        new_course = to_model(data)
        self.session.add(new_course)
        await self.session.flush()
        return new_course

    async def get_by_id(self, course_id: UUID) -> CourseModel | None:
        result = await self.session.execute(
            select(CourseModel)
            .where(CourseModel.id == course_id, CourseModel.is_deleted == False)
        )
        course = result.scalar_one_or_none()
        return course

    async def update(self, course: CourseModel, data: CourseUpdate) -> CourseModel:
        updated_course = apply_update(course, data)
        await self.session.flush()
        return updated_course

    async def delete(self, course: CourseModel) -> CourseModel:
        course.is_deleted = True
        await self.session.flush()
        return course
