from pydantic import BaseModel, ConfigDict
from typing import Optional

class AsignacionBase(BaseModel):
    auto_id: int
    dueno_id: int

class AsignacionCreate(AsignacionBase):
    pass

class AsignacionUpdate(BaseModel):
    auto_id: Optional[int] = None
    dueno_id: Optional[int] = None

class AsignacionSchema(AsignacionBase):
    id: int

    model_config = ConfigDict(from_attributes=True)