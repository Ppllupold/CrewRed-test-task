# app/crud/places.py
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.models import ProjectPlace, TravelProject
from app.schemas.schemas import ProjectPlaceCreate, ProjectPlaceUpdate


def get_places(db: Session, project_id: int) -> list[ProjectPlace]:
    return list(
        db.scalars(
            select(ProjectPlace).where(ProjectPlace.project_id == project_id)
        ).all()
    )


def get_place(db: Session, project_id: int, place_id: int) -> ProjectPlace | None:
    return db.scalars(
        select(ProjectPlace).where(
            ProjectPlace.project_id == project_id, ProjectPlace.id == place_id
        )
    ).first()


def create_place(
    db: Session, project_id: int, data: ProjectPlaceCreate
) -> ProjectPlace:
    place = ProjectPlace(
        project_id=project_id,
        external_id=data.external_id,
        notes=data.notes,
    )
    db.add(place)
    db.commit()
    db.refresh(place)
    return place


def update_place(
    db: Session, place: ProjectPlace, data: ProjectPlaceUpdate
) -> ProjectPlace:
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(place, field, value)
    db.commit()
    db.refresh(place)

    project = place.project
    if all(p.is_visited for p in project.places):
        project.is_completed = True
        db.commit()

    return place
