from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models import AutoTabla
from schemas import AutoCreate, AutoSchema, AutoUpdate

router = APIRouter(prefix="/autos", tags=["Autos"])

@router.get("", response_model=list[AutoSchema])
def listar_autos(db: Session = Depends(get_db)):
    return db.query(AutoTabla).all()

@router.get("/{auto_id}", response_model=AutoSchema)
def obtener_auto(auto_id: int, db: Session = Depends(get_db)):
    auto = db.query(AutoTabla).filter(AutoTabla.id == auto_id).first()
    if not auto:
        raise HTTPException(status_code=404, detail="Auto no encontrado")
    return auto

@router.post("", response_model=AutoSchema, status_code=status.HTTP_201_CREATED)
def crear_auto(auto_in: AutoCreate, db: Session = Depends(get_db)):
    nuevo_auto = AutoTabla(**auto_in.model_dump())
    db.add(nuevo_auto)
    db.commit()
    db.refresh(nuevo_auto)
    return nuevo_auto

@router.put("/{auto_id}", response_model=AutoSchema)
def actualizar_auto(auto_id: int, auto_in: AutoUpdate, db: Session = Depends(get_db)):
    auto = db.query(AutoTabla).filter(AutoTabla.id == auto_id).first()
    if not auto:
        raise HTTPException(status_code=404, detail="Auto no encontrado")
    
    datos = auto_in.model_dump(exclude_unset=True)
    for clave, valor in datos.items():
        setattr(auto, clave, valor)
        
    db.commit()
    db.refresh(auto)
    return auto

@router.delete("/{auto_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_auto(auto_id: int, db: Session = Depends(get_db)):
    auto = db.query(AutoTabla).filter(AutoTabla.id == auto_id).first()
    if not auto:
        raise HTTPException(status_code=404, detail="Auto no encontrado")
    db.delete(auto)
    db.commit()