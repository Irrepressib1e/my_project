from uuid import UUID

from src.repositories.courses import CourseRepo
from src.schemas.courses import CourseCreate, CourseUpdate


class CourseService:
    def __init__(self, repo: CourseRepo):
        self.repo = repo

    async def create(self, data: CourseCreate):
        return await self.repo.create(data)

    async def get_by_id(self, course_id: UUID):
        return await self.repo.get_by_id(course_id)

    async def update(self, course_id: UUID, course_data: CourseUpdate):
        return await self.repo.update(course_id, course_data)

    async def delete(self, course_id: UUID):
        return await self.repo.delete(course_id)
