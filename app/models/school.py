from datetime import datetime

from sqlalchemy import String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.types import UtcDateTime


class School(Base):
    __tablename__ = "schools"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    address: Mapped[str | None] = mapped_column(String(500))
    created_at: Mapped[datetime] = mapped_column(UtcDateTime, server_default=func.now())

    students: Mapped[list["Student"]] = relationship(back_populates="school")
    devices: Mapped[list["Device"]] = relationship(back_populates="school")


from app.models.device import Device  # noqa: E402
from app.models.student import Student  # noqa: E402
