from database import engine, Base, SessionLocal
from models import AutoTabla

AUTOS_SEMILLA = [
    {
        "placa": "ABC-123",
        "marca": "Toyota",
        "modelo": "Corolla"
    },
    {
        "placa": "XYZ-789",
        "marca": "Honda",
        "modelo": "Civic"
    },
    {
        "placa": "MEX-456",
        "marca": "Ford",
        "modelo": "Mustang"
    }
]

def setup():
    print("🛠️  Iniciando Setup de Base de Datos de Autos...")
    
    # 1. Crear estructura de tablas si no existen
    Base.metadata.create_all(bind=engine)
    print("✅ Fase 1: Estructura de tablas de Autos lista.")

    db = SessionLocal()
    try:
        print("🌱 Sembrando registros iniciales de Autos...")
        for auto in AUTOS_SEMILLA:
            # Validar si el registro ya existe por su placa
            existente = db.query(AutoTabla).filter(
                AutoTabla.placa == auto["placa"]
            ).first()

            if not existente:
                nuevo_auto = AutoTabla(
                    placa=auto["placa"],
                    marca=auto["marca"],
                    modelo=auto["modelo"]
                )
                db.add(nuevo_auto)
                print(f"   -> Auto inyectado de forma segura: {auto['marca']} {auto['modelo']} ({auto['placa']})")

        db.commit()
        print("🚀 La base de datos de Autos ha sido inicializada y sembrada con éxito.")

    except Exception as e:
        db.rollback()
        print(f"❌ Error crítico durante el sembrado de Autos: {e}")
        raise e
    finally:
        db.close()

if __name__ == "__main__":
    setup()