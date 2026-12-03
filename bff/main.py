from contextlib import asynccontextmanager
from fastapi import FastAPI
import httpx

# Importamos el módulo de rutas actualizado dentro de la carpeta crs/router/
from src.router import relacion, autos, duenos

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Inicializa el cliente HTTP global para el BFF
    app.state.http_client = httpx.AsyncClient(timeout=10.0)
    yield
    # Cierra el cliente al apagar la aplicación
    await app.state.http_client.aclose()

app = FastAPI(title="BFF Ecosistema Autos", lifespan=lifespan)

# ==============================================================================
# REGISTRO DE ROUTERS (ORQUESTACIÓN)
# ==============================================================================
# Incluir el router definido en relacion.py
app.include_router(relacion.router)
app.include_router(autos.router)
app.include_router(duenos.router)