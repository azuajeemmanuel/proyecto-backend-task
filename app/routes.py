from fastapi import APIRouter, HTTPException, Query
from typing import List
from . import crud
from .models import Tarea, TareaCrear, TareaModificar

router = APIRouter()

@router.post("/tareas", response_model=Tarea)
def crear_tarea_endpoint(tarea_en: TareaCrear):
    tarea = crud.crear_tarea(tarea_en)
    if not tarea:
        raise HTTPException(status_code=400, detail="Error al crear la tarea")
    return tarea

@router.get("/tareas", response_model=List[Tarea])
def listar_tareas_endpoint(skip: int = Query(0, ge=0), limit: int = Query(100, ge=1, le=1000)):
    return crud.listar_tareas(skip=skip, limit=limit)

@router.get("/tareas/{tarea_id}", response_model=Tarea)
def listar_tarea_endpoint(tarea_id: int):
    tarea = crud.listar_tarea(tarea_id)
    if not tarea:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    return tarea

@router.put("/tareas/{tarea_id}", response_model=Tarea)
def modificar_tarea_endpoint(tarea_id: int, tarea_en: TareaModificar):
    tarea = crud.modificar_tarea(tarea_id, tarea_en)
    if not tarea:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    return tarea

@router.delete("/tareas/{tarea_id}")
def eliminar_tarea_endpoint(tarea_id: int):
    ok = crud.eliminar_tarea(tarea_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    return {"ok": True}