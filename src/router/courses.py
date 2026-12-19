from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from src.db import get_session
from src.repositories.courses import CourseRepo
from src.schemas.courses import CourseRead, CourseCreate, CourseUpdate
from src.services.courses import CourseService

router = APIRouter()


async def get_db() -> AsyncSession:
    async with get_session() as session:
        yield session


@router.post("/courses", response_model=CourseRead)
async def create_course(data: CourseCreate, session: AsyncSession = Depends(get_db)):
    repo = CourseRepo(session)
    service = CourseService(repo)
    return await service.create(data)


@router.get("/courses/{course_id}", response_model=CourseRead)
async def get_course(course_id: UUID, session: AsyncSession = Depends(get_db)):
    repo = CourseRepo(session)
    service = CourseService(repo)
    course = await service.get_by_id(course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Курс не найден")
    return course


@router.patch("/courses/{course_id}", response_model=CourseRead)
async def edit_course(course_id: UUID, data: CourseUpdate, session: AsyncSession = Depends(get_db)):
    repo = CourseRepo(session)
    service = CourseService(repo)
    updated_course = await service.update(course_id, data)
    if not updated_course:
        raise HTTPException(status_code=404, detail="Курс не найден")
    return updated_course


@router.delete("/courses/{course_id}")
async def delete_course(course_id: UUID, session: AsyncSession = Depends(get_db)):
    repo = CourseRepo(session)
    service = CourseService(repo)
    course_to_delete = await service.delete(course_id)
    if not course_to_delete:
        raise HTTPException(status_code=404, detail="Курс не найден")
    return {"status": "Курс успешно удалён"}
