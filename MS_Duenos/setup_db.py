from database import engine, Base, SessionLocal
from models import DuenoTabla

DUENOS_SEMILLA = [
    {
        "nombre": "Carlos",
        "apellido_paterno": "López",
        "apellido_materno": "Díaz"
    },
    {
        "nombre": "Ana",
        "apellido_paterno": "Martínez",
        "apellido_materno": "Ruiz"
    },
    {
        "nombre": "Juan",
        "apellido_paterno": "Pérez",
        "apellido_materno": "Gómez"
    }
]

def setup():
    print("🛠️  Iniciando Setup de Base de Datos de Dueños...")
    
    # 1. Crear estructura de tablas si no existen
    Base.metadata.create_all(bind=engine)
    print("✅ Fase 1: Estructura de tablas de Dueños lista.")

    db = SessionLocal()
    try:
        print("🌱 Sembrando registros demográficos base de Dueños...")
        for dueno in DUENOS_SEMILLA:
            # Validar si el dueño ya existe por su nombre completo
            existente = db.query(DuenoTabla).filter(
                DuenoTabla.nombre == dueno["nombre"],
                DuenoTabla.apellido_paterno == dueno["apellido_paterno"],
                DuenoTabla.apellido_materno == dueno["apellido_materno"]
            ).first()

            if not existente:
                nuevo_dueno = DuenoTabla(
                    nombre=dueno["nombre"],
                    apellido_paterno=dueno["apellido_paterno"],
                    apellido_materno=dueno["apellido_materno"]
                )
                db.add(nuevo_dueno)
                print(f"   -> Dueño inyectado de forma segura: {dueno['nombre']} {dueno['apellido_paterno']}")

        db.commit()
        print("🚀 El padrón de dueños ha sido inicializado y sembrado con éxito.")

    except Exception as e:
        db.rollback()
        print(f"❌ Error crítico durante el sembrado de Dueños: {e}")
        raise e
    finally:
        db.close()

if __name__ == "__main__":
    setup()