from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models import AsignacionTabla
from schemas import AsignacionCreate, AsignacionSchema, AsignacionUpdate

router = APIRouter()

# --- CRUD DE ASIGNACIONES (REFERENCIAS LÓGICAS) ---

@router.get("/asignaciones", tags=["Asignaciones"])
def listar_asignaciones(
    limit: int = 10, 
    offset: int = 0, 
    db: Session = Depends(get_db)
):
    query = db.query(AsignacionTabla)
    total = query.count()
    elementos = query.offset(offset).limit(limit).all()
    
    return {
        "total": total,
        "limit": limit,
        "offset": offset,
        "data": [AsignacionSchema.model_validate(e) for e in elementos] # O simplemente los elementos si usas Pydantic v2 con from_attributes
    }

@router.post("/asignaciones", response_model=AsignacionSchema, status_code=status.HTTP_201_CREATED, tags=["Asignaciones"])
def crear_asignacion(asig: AsignacionCreate, db: Session = Depends(get_db)):
    nueva = AsignacionTabla(**asig.model_dump())
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva

@router.delete("/asignaciones/{id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Asignaciones"])
def eliminar_asignacion(id: int, db: Session = Depends(get_db)):
    asig = db.query(AsignacionTabla).filter(AsignacionTabla.id == id).first()
    if not asig:
        raise HTTPException(status_code=404, detail="Asignación no encontrada")
    db.delete(asig)
    db.commit()

@router.patch("/asignaciones/{id}", response_model=AsignacionSchema, tags=["Asignaciones"])
def actualizar_asignacion(id: int, asig_in: AsignacionUpdate, db: Session = Depends(get_db)):
    asig = db.query(AsignacionTabla).filter(AsignacionTabla.id == id).first()
    if not asig:
        raise HTTPException(status_code=404, detail="Asignación no encontrada")
    
    update_data = asig_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(asig, key, value)
        
    db.commit()
    db.refresh(asig)
    return asig