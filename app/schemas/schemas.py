# app/schemas/schemas.py
from datetime import date
from pydantic import BaseModel, Field

# ── ProjectPlace schemas ──────────────────────────────


class ProjectPlaceShort(BaseModel):
    project_id: int
    notes: str | None
    is_visited: bool

    model_config = {"from_attributes": True}


class ProjectPlaceCreate(BaseModel):
    external_id: int
    notes: str | None = None


class ProjectPlaceUpdate(BaseModel):
    notes: str | None = None
    is_visited: bool | None = None


class ProjectPlaceResponse(BaseModel):
    id: int
    project_id: int
    external_id: int
    notes: str | None
    is_visited: bool

    model_config = {"from_attributes": True}


class TravelProjectCreate(BaseModel):
    name: str
    description: str | None = None
    start_date: date | None = None
    places: list[ProjectPlaceCreate] = Field(default_factory=list)


class TravelProjectUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    start_date: date | None = None


class TravelProjectResponse(BaseModel):
    id: int
    name: str
    description: str | None
    start_date: date | None
    is_completed: bool
    places: list[ProjectPlaceShort] = Field(default_factory=list)

    model_config = {"from_attributes": True}


TravelProjectResponse.model_rebuild()
