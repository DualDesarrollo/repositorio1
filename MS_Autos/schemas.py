from pydantic import BaseModel, ConfigDict
from typing import Optional

class AutoBase(BaseModel):
    placa: str
    marca: str
    modelo: Optional[str] = None

class AutoCreate(AutoBase):
    pass

class AutoUpdate(BaseModel):
    placa: Optional[str] = None
    marca: Optional[str] = None
    modelo : Optional[str] = None

class AutoSchema(AutoBase):
    id: int

    model_config = ConfigDict(from_attributes=True)