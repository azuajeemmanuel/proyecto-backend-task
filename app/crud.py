from typing import List, Optional
from sqlmodel import Session, select
from .database import engine
from .models import Tarea, TareaCrear, TareaModificar

def crear_tarea(tarea_en: TareaCrear) -> Tarea:
    with Session(engine) as session:
        tarea = Tarea.from_orm(tarea_en)
        session.add(tarea)
        session.commit()
        session.refresh(tarea)
        return tarea

def listar_tarea(tarea_id: int) -> Optional[Tarea]:
    with Session(engine) as session:
        tarea = session.get(Tarea, tarea_id)
        return tarea

def listar_tareas(skip: int = 0, limit: int = 100) -> List[Tarea]:
    with Session(engine) as session:
        statement = select(Tarea).offset(skip).limit(limit)
        result = session.exec(statement).all()
        return result

def modificar_tarea(tarea_id: int, tarea_en: TareaModificar) -> Optional[Tarea]:
    with Session(engine) as session:
        tarea = session.get(Tarea, tarea_id)
        if not tarea:
            return None
        tarea_data = tarea_en.dict(exclude_unset=True)
        for key, value in tarea_data.items():
            setattr(tarea, key, value)
        session.add(tarea)
        session.commit()
        session.refresh(tarea)
        return tarea

def eliminar_tarea(tarea_id: int) -> bool:
    with Session(engine) as session:
        tarea = session.get(Tarea, tarea_id)
        if not tarea:
            return False
        session.delete(tarea)
        session.commit()
        return True