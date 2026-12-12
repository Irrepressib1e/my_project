FROM python:3.14-slim
WORKDIR /app
COPY pyproject.toml poetry.lock ./
ENV POETRY_VIRTUALENVS_CREATE=false
RUN pip install poetry
RUN poetry install --no-root
COPY . .
CMD ["uvicorn", "src.application:get_app", "--host", "0.0.0.0", "--port", "8000"]