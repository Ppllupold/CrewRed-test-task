from datetime import date

from sqlalchemy import String, ForeignKey, Text
from sqlalchemy.orm import relationship, Mapped, mapped_column

from app.core.database import Base


class TravelProject(Base):
    __tablename__ = "travel_projects"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    start_date: Mapped[date] = mapped_column(nullable=True)
    is_completed: Mapped[bool] = mapped_column(default=False)

    places: Mapped[list["ProjectPlace"]] = relationship(
        back_populates="project",
        cascade="all, delete-orphan",
        lazy="selectin",
    )


class ProjectPlace(Base):
    __tablename__ = "project_places"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    project_id: Mapped[int] = mapped_column(ForeignKey("travel_projects.id"))
    external_id: Mapped[int]
    notes: Mapped[str | None] = mapped_column(Text)
    is_visited: Mapped[bool] = mapped_column(default=False)
    project: Mapped["TravelProject"] = relationship(back_populates="places")
