from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.crud import projects as project_crud
from app.crud.projects import get_project_or_404
from app.schemas.schemas import (
    TravelProjectCreate,
    TravelProjectUpdate,
    TravelProjectResponse,
)
from app.services.art_service import validate_artwork

router = APIRouter(prefix="/projects", tags=["Projects"])


@router.get("/", response_model=list[TravelProjectResponse])
def get_projects(db: Session = Depends(get_db)):
    return project_crud.get_projects(db)


@router.get("/{project_id}", response_model=TravelProjectResponse)
def get_project_by_id(project_id: int, db: Session = Depends(get_db)):
    return get_project_or_404(project_id, db)


@router.post("/", response_model=TravelProjectResponse)
def create_project(data: TravelProjectCreate, db: Session = Depends(get_db)):
    for place_data in data.places:
        artwork = validate_artwork(place_data.external_id)
        if not artwork:
            raise HTTPException(
                status_code=404,
                detail=f"Artwork {place_data.external_id} not found in Art Institute API",
            )
    if len(data.places) > 10:
        raise HTTPException(status_code=400, detail="Maximum 10 places per project")

    return project_crud.create_project(db, data)


@router.patch("/{project_id}", response_model=TravelProjectResponse)
def update_project(
    project_id: int, data: TravelProjectUpdate, db: Session = Depends(get_db)
):
    project = get_project_or_404(project_id, db)
    return project_crud.update_project(db, project, data)


@router.delete("/{project_id}", status_code=204)
def delete_project(project_id: int, db: Session = Depends(get_db)):
    project = get_project_or_404(project_id, db)
    if any(place.is_visited for place in project.places):
        raise HTTPException(
            status_code=400, detail="Cannot delete project with visited places"
        )
    project_crud.delete_project(db, project)
