from uuid import UUID

from fastapi import APIRouter, Depends

from src.dependencies import get_course_service
from src.schemas.courses import CourseRead, CourseCreate, CourseUpdate, CourseDeleteResponse
from src.services.courses import CourseService

router = APIRouter()


@router.post("/courses", response_model=CourseRead, status_code=201)
async def create_course(data: CourseCreate, service: CourseService = Depends(get_course_service)):
    return await service.create(data)


@router.get("/courses/{course_id}", response_model=CourseRead)
async def get_course(course_id: UUID, service: CourseService = Depends(get_course_service)):
    course = await service.get_by_id(course_id)
    return course


@router.patch("/courses/{course_id}", response_model=CourseRead)
async def edit_course(course_id: UUID, data: CourseUpdate, service: CourseService = Depends(get_course_service)):
    updated_course = await service.update(course_id, data)
    return updated_course


@router.delete("/courses/{course_id}", response_model=CourseDeleteResponse, status_code=200)
async def delete_course(course_id: UUID, service: CourseService = Depends(get_course_service)):
    await service.delete(course_id)
    return CourseDeleteResponse(message="Курс успешно удален")
