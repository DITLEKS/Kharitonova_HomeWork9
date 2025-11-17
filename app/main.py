from fastapi import FastAPI
from .routes import router
from .services import StudentService
from .database import SessionLocal

app = FastAPI(
    title="Students API",
    description="API для работы со студентами",
    version="1.0.0"
)

app.include_router(router)

@app.on_event("startup")
def startup():
    """При старте приложения заполняем БД из CSV"""
    from . import models
    db = SessionLocal()
    service = StudentService(db)
    
    if db.query(models.Student).count() == 0:
        if service.fill_from_csv():
            print("✓ БД заполнена из CSV")
    db.close()

@app.get("/health")
def health_check():
    return {"status": "ok"}
