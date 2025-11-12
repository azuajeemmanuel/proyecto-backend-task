from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import router as tareas_router
from .database import crear_db_tablas
from .config import settings
from fastapi.staticfiles import StaticFiles
import os

app = FastAPI(title="Servicio CRUD de Tareas")


origins = [
    "http://localhost:19006",
    "http://127.0.0.1:19006",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(tareas_router)

static_dir = os.path.join(os.getcwd(), "static")
if os.path.isdir(static_dir):
    app.mount("/", StaticFiles(directory=static_dir, html=True), name="static")
else:
    print(f"Advertencia: directorio estático no encontrado: {static_dir}")


@app.on_event("startup")
def on_startup():
    crear_db_tablas()

@app.get("/health")
def health():
    return {"status": "ok"}