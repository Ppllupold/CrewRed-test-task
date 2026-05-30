# app/routers/places.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.crud import places as places_crud
from app.crud.projects import get_project_or_404
from app.schemas.schemas import (
    ProjectPlaceCreate,
    ProjectPlaceUpdate,
    ProjectPlaceResponse,
)
from app.services.art_service import validate_artwork

router = APIRouter(prefix="/projects/{project_id}/places", tags=["Places"])


@router.get("/", response_model=list[ProjectPlaceResponse])
def get_places(project_id: int, db: Session = Depends(get_db)):
    get_project_or_404(project_id, db)
    return places_crud.get_places(db, project_id)


@router.get("/{place_id}", response_model=ProjectPlaceResponse)
def get_place(project_id: int, place_id: int, db: Session = Depends(get_db)):
    place = places_crud.get_place(db, project_id, place_id)
    if not place:
        raise HTTPException(status_code=404, detail="Place not found")
    return place


@router.post("/", response_model=ProjectPlaceResponse)
def create_place(
    project_id: int, data: ProjectPlaceCreate, db: Session = Depends(get_db)
):
    project = get_project_or_404(project_id, db)

    if len(project.places) >= 10:
        raise HTTPException(status_code=400, detail="Maximum 10 places per project")

    existing_ids = [place.external_id for place in project.places]

    if data.external_id in existing_ids:
        raise HTTPException(
            status_code=400, detail="Place already exists in this project"
        )

    artwork = validate_artwork(data.external_id)
    if not artwork:
        raise HTTPException(
            status_code=400, detail="Artwork not found in Art Institute API"
        )
    return places_crud.create_place(db, project_id, data)


@router.patch("/{place_id}", response_model=ProjectPlaceResponse)
def update_project_place(
    project_id: int,
    place_id: int,
    data: ProjectPlaceUpdate,
    db: Session = Depends(get_db),
):
    place = places_crud.get_place(db, project_id, place_id)
    if not place:
        raise HTTPException(status_code=404, detail="Place not found")
    return places_crud.update_place(db, place, data)
