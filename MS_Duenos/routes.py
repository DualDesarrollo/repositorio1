from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models import DuenoTabla
from schemas import DuenoCreate, DuenoSchema, DuenoUpdate

router = APIRouter(prefix="/duenos", tags=["Dueños"])

@router.get("", response_model=list[DuenoSchema])
def listar_duenos(db: Session = Depends(get_db)):
    return db.query(DuenoTabla).all()

@router.get("/{dueno_id}", response_model=DuenoSchema)
def obtener_dueno(dueno_id: int, db: Session = Depends(get_db)):
    dueno = db.query(DuenoTabla).filter(DuenoTabla.id == dueno_id).first()
    if not dueno:
        raise HTTPException(status_code=404, detail="Dueño no encontrado")
    return dueno

@router.post("", response_model=DuenoSchema, status_code=status.HTTP_201_CREATED)
def crear_dueno(dueno_in: DuenoCreate, db: Session = Depends(get_db)):
    nuevo_dueno = DuenoTabla(**dueno_in.model_dump())
    db.add(nuevo_dueno)
    db.commit()
    db.refresh(nuevo_dueno)
    return nuevo_dueno

@router.put("/{dueno_id}", response_model=DuenoSchema)
def actualizar_dueno(dueno_id: int, dueno_in: DuenoUpdate, db: Session = Depends(get_db)):
    dueno = db.query(DuenoTabla).filter(DuenoTabla.id == dueno_id).first()
    if not dueno:
        raise HTTPException(status_code=404, detail="Dueño no encontrado")
    
    datos = dueno_in.model_dump(exclude_unset=True)
    for clave, valor in datos.items():
        setattr(dueno, clave, valor)
        
    db.commit()
    db.refresh(dueno)
    return dueno

@router.delete("/{dueno_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_dueno(dueno_id: int, db: Session = Depends(get_db)):
    dueno = db.query(DuenoTabla).filter(DuenoTabla.id == dueno_id).first()
    if not dueno:
        raise HTTPException(status_code=404, detail="Dueño no encontrado")
    db.delete(dueno)
    db.commit()