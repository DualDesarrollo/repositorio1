from fastapi import FastAPI
from database import engine, Base
from routes import router as duenos_router

# Crea las tablas automáticamente en la base de datos si no existen
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Microservicio de Dueños", version="1.0.0")

app.include_router(duenos_router)