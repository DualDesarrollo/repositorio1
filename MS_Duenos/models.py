from sqlalchemy import Column, Integer, String
from database import Base

class DuenoTabla(Base):
    __tablename__ = "dueno"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100), nullable=False)
    apellido_paterno = Column(String(100), nullable=False)
    apellido_materno = Column(String(100), nullable=False)