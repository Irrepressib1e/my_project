from fastapi import FastAPI, Request
from starlette.middleware.cors import CORSMiddleware
from starlette.responses import JSONResponse

from src.exceptions import CourseNotFoundException
from src.router.healthcheck import router
from src.router.courses import router as courses_router


def setup_routers(app: FastAPI):
    app.include_router(router)
    app.include_router(courses_router)


def get_app() -> FastAPI:
    app = FastAPI(
        docs_url='/docs',
        openapi_url='/openapi.json',
        default_response_class=JSONResponse,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=['*'],
        allow_credentials=True,
        allow_methods=['*'],
        allow_headers=['*'],
    )

    setup_routers(app)

    @app.exception_handler(CourseNotFoundException)
    async def course_not_found_handler(request: Request, exc: CourseNotFoundException):
        return JSONResponse(status_code=404, content={"detail": str(exc)})

    return app
