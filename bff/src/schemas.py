from pydantic import BaseModel, ConfigDict
from typing import List, Optional

# ==============================================================================
# ESQUEMAS PARA AUTOS
# ==============================================================================

class AutoCreate(BaseModel):
    placa: str
    marca: str
    modelo: Optional[str] = None
    model_config = ConfigDict(from_attributes=True)

class AutoUpdate(BaseModel):
    placa: Optional[str] = None
    marca: Optional[str] = None
    modelo: Optional[str] = None
    model_config = ConfigDict(from_attributes=True)

class AutoOut(BaseModel):
    id: int
    placa: str
    marca: str
    modelo: Optional[str] = None
    model_config = ConfigDict(from_attributes=True)


# ==============================================================================
# ESQUEMAS PARA DUEÑOS
# ==============================================================================

class DuenoCreate(BaseModel):
    nombre: str
    apellido_paterno: str
    apellido_materno: str
    model_config = ConfigDict(from_attributes=True)

class DuenoUpdate(BaseModel):
    nombre: Optional[str] = None
    apellido_paterno: Optional[str] = None
    apellido_materno: Optional[str] = None
    model_config = ConfigDict(from_attributes=True)

class DuenoOut(BaseModel):
    id: int
    nombre: str
    apellido_paterno: str
    apellido_materno: str
    model_config = ConfigDict(from_attributes=True)


# ==============================================================================
# ESQUEMAS PARA RELACIONES
# ==============================================================================

# 1. Esquema para crear relación tradicional (solo con IDs existentes)
class RelacionAutosDuenosCreateBFF(BaseModel):
    auto_id: int
    dueno_id: int
    model_config = ConfigDict(from_attributes=True)

class RelacionAutosDuenosUpdateBFF(BaseModel):
    auto_id: Optional[int] = None
    dueno_id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class RelacionAutosDuenosOutBFF(BaseModel):
    id: int
    auto: AutoOut
    dueno: DuenoOut
    model_config = ConfigDict(from_attributes=True)

class RelacionAutosDuenosPaginatedOut(BaseModel):
    total: int
    limit: int
    offset: int
    data: List[RelacionAutosDuenosOutBFF]
    model_config = ConfigDict(from_attributes=True)