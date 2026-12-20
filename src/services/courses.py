from uuid import UUID

from src.exceptions import CourseNotFoundException
from src.models.courses import CourseModel
from src.repositories.courses import CourseRepo
from src.schemas.courses import CourseCreate, CourseUpdate


class CourseService:
    def __init__(self, repo: CourseRepo):
        self.repo = repo

    async def create(self, data: CourseCreate):
        return await self.repo.create(data)

    async def get_by_id(self, course_id: UUID):
        course = await self.repo.get_by_id(course_id)
        if course is None:
            raise CourseNotFoundException(course_id)
        return course

    async def update(self, course_id: UUID, course_data: CourseUpdate) -> CourseModel:
        course = await self.get_by_id(course_id)
        return await self.repo.update(course, course_data)

    async def delete(self, course_id: UUID) -> CourseModel:
        course = await self.get_by_id(course_id)
        return await self.repo.delete(course)
