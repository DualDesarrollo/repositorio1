from sqlalchemy import Column, Integer, String
from database import Base

class AutoTabla(Base):
    __tablename__ = "auto"

    id = Column(Integer, primary_key=True, autoincrement=True)
    placa = Column(String(15), unique=True, nullable=False)
    marca = Column(String(50), nullable=False)
    modelo = Column(String(30), nullable=True)