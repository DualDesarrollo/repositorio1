from sqlalchemy import Column, Integer
from database import Base

class AsignacionTabla(Base):
    __tablename__ = "autos_duenos"

    id = Column(Integer, primary_key=True, autoincrement=True)
    auto_id = Column(Integer, nullable=False)   # Referencia lógica a ms-autos
    dueno_id = Column(Integer, nullable=False)  # Referencia lógica a ms-duenos