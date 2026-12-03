from database import engine, Base, SessionLocal
from models import AsignacionTabla

ASIGNACIONES_SEMILLA = [
    {"auto_id": 1, "dueno_id": 1},
    {"auto_id": 2, "dueno_id": 2},
    {"auto_id": 3, "dueno_id": 3}
]

def setup():
    print("🛠️  Iniciando Setup de Base de Datos de Asignaciones (BFF)...")
    
    # 1. Crear estructura de tablas si no existen
    Base.metadata.create_all(bind=engine)
    print("✅ Fase 1: Estructura de tabla de asignaciones lista.")

    db = SessionLocal()
    try:
        print("🌱 Sembrando asignaciones iniciales...")
        for asig in ASIGNACIONES_SEMILLA:
            # Validar si la relación lógica ya existe
            existente = db.query(AsignacionTabla).filter(
                AsignacionTabla.auto_id == asig["auto_id"],
                AsignacionTabla.dueno_id == asig["dueno_id"]
            ).first()

            if not existente:
                nueva_asig = AsignacionTabla(
                    auto_id=asig["auto_id"],
                    dueno_id=asig["dueno_id"]
                )
                db.add(nueva_asig)
                print(f"   -> Asignación inyectada: Auto ID {asig['auto_id']} <-> Dueño ID {asig['dueno_id']}")

        db.commit()
        print("🚀 Las asignaciones han sido sembradas con éxito.")

    except Exception as e:
        db.rollback()
        print(f"❌ Error crítico durante el sembrado de Asignaciones: {e}")
        raise e
    finally:
        db.close()

if __name__ == "__main__":
    setup()