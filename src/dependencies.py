from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.db import get_session
from src.repositories.courses import CourseRepo
from src.services.courses import CourseService


async def get_db() -> AsyncSession:
    async with get_session() as session:
        yield session


def get_course_repo(session: AsyncSession = Depends(get_db)) -> CourseRepo:
    return CourseRepo(session)


def get_course_service(repo: CourseRepo = Depends(get_course_repo)) -> CourseService:
    return CourseService(repo)
