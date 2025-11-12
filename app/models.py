from typing import Optional
from sqlmodel import SQLModel, Field
from datetime import datetime

class TareaBase(SQLModel):
    titulo: str
    descripcion: Optional[str] = None
    completado: bool = False

class Tarea(TareaBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    fecha_creacion: datetime = Field(default_factory=datetime.utcnow)

class TareaCrear(TareaBase):
    pass

class TareaModificar(SQLModel):
    titulo: Optional[str] = None
    descripcion: Optional[str] = None
    completado: Optional[bool] = None