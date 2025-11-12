from sqlmodel import SQLModel, create_engine
from .config import settings

def get_bd_url() -> str:
    if settings.DATABASE_URL:
        return settings.DATABASE_URL
    return (
        f"postgresql+psycopg2://{settings.POSTGRES_USER}:{settings.POSTGRES_PASSWORD}@"
        f"{settings.POSTGRES_HOST}:{settings.POSTGRES_PORT}/{settings.POSTGRES_DB}"
    )

DATABASE_URL = get_bd_url()
engine = create_engine(DATABASE_URL, echo=False)

from sqlalchemy.exc import OperationalError
import time

def crear_db_tablas(retries: int = 30, delay: float = 1.0) -> None:
    last_exc = None
    for attempt in range(1, retries + 1):
        try:
            with engine.connect() as conn:
                break
        except OperationalError as exc:
            last_exc = exc
            time.sleep(delay)
    else:
        raise RuntimeError(f"No se pudo conectar a la base de datos tras intentos") from last_exc

    from . import models

    SQLModel.metadata.create_all(engine)

    from sqlmodel import Session, select
    from .models import Tarea

    with Session(engine) as session:
        existente = session.exec(select(Tarea)).first()
        if not existente:
            session.add(Tarea(titulo="Tarea 1", descripcion="crear frontend en react", completado=False))
            session.add(Tarea(titulo="Tarea 2", descripcion="crear backend con python", completado=False))
            session.add(Tarea(titulo="Tarea 3", descripcion="configurar PostgreSQL", completado=False))
            session.commit()