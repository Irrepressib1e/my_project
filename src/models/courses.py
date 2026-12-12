import sqlalchemy as sa
from src.models.base import Base
from sqlalchemy.orm import Mapped, mapped_column
from uuid import UUID, uuid4


class CourseModel(Base):
    __tablename__ = 'courses'
    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    title: Mapped[str] = mapped_column(sa.String(), nullable=False)
    teacher: Mapped[str] = mapped_column(sa.String(), nullable=False)
    duration: Mapped[int] = mapped_column(sa.Integer(), nullable=False)
