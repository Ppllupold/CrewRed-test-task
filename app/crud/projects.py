from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.models import TravelProject, ProjectPlace
from app.schemas.schemas import TravelProjectCreate, TravelProjectUpdate


def get_project_or_404(project_id: int, db: Session):
    from fastapi import HTTPException

    project = get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


def get_projects(db: Session) -> list[TravelProject]:
    return list(db.scalars(select(TravelProject)).all())


def get_project(db: Session, project_id: int) -> TravelProject | None:
    return db.scalar(select(TravelProject).where(TravelProject.id == project_id))


def create_project(db: Session, data: TravelProjectCreate) -> TravelProject:
    project = TravelProject(**data.model_dump(exclude={"places"}))
    db.add(project)
    db.flush()

    for place in data.places:
        place = ProjectPlace(project_id=project.id, **place.model_dump())
        db.add(place)
    db.commit()
    db.refresh(project)
    return project


def update_project(
    db: Session, project: TravelProject, data: TravelProjectUpdate
) -> TravelProject:
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(project, field, value)

    db.commit()
    db.refresh(project)
    return project


def delete_project(db: Session, project: TravelProject) -> None:
    db.delete(project)
    db.commit()
