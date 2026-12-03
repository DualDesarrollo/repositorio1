from pydantic import BaseModel, ConfigDict
from typing import Optional

class DuenoBase(BaseModel):
    nombre: str
    apellido_paterno: str
    apellido_materno: str

class DuenoCreate(DuenoBase):
    pass

class DuenoUpdate(BaseModel):
    nombre: Optional[str] = None
    apellido_paterno: Optional[str] = None
    apellido_materno: Optional[str] = None

class DuenoSchema(DuenoBase):
    id: int

    model_config = ConfigDict(from_attributes=True)