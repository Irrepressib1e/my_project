from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.models.courses import CourseModel
from src.schemas.courses import CourseCreate, CourseUpdate
from uuid import UUID


class CourseRepo:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, data: CourseCreate) -> CourseModel:
        new_course = CourseModel(**data.model_dump())
        self.session.add(new_course)
        await self.session.commit()
        return new_course

    async def get_by_id(self, course_id: UUID) -> CourseModel | None:
        result = await self.session.execute(
            select(CourseModel)
            .where(CourseModel.id == course_id)
        )
        course = result.scalar_one_or_none()
        return course

    async def update(self, course_id: UUID, data: CourseUpdate) -> CourseModel | None:
        course = await self.get_by_id(course_id)
        if course is None:
            return None

        if data.title is not None:
            course.title = data.title
        if data.teacher is not None:
            course.teacher = data.teacher
        if data.duration is not None:
            course.duration = data.duration

        await self.session.commit()
        return course

    async def delete(self, course_id: UUID) -> bool:
        course = await self.get_by_id(course_id)
        if course is None:
            return False

        await self.session.delete(course)
        await self.session.commit()
        return True
