# app/main.py
from fastapi import FastAPI
from app.core.config import settings
from app.routers import projects, places

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG,
)

app.include_router(projects.router)
app.include_router(places.router)


@app.get("/")
def root():
    return {"message": "Travel Planner API"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
    )
