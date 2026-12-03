import os
import httpx
import logging
from fastapi import APIRouter, HTTPException, Request, status, Body
from typing import Any, List, Optional

from .. import schemas as schemas_bff

router = APIRouter(prefix="/autos", tags=["BFF Autos"])
logger = logging.getLogger("bff.routers.autos")

# ==============================================================================
# CONFIGURACIÓN DE URL DEL MICROSERVICIO DE AUTOS
# ==============================================================================
MS_AUTOS_ROUTE = os.getenv("MS_AUTOS_URL", "http://ms_autos:8000").rstrip("/")

# ==============================================================================
# ENDPOINTS DEL BFF PARA AUTOS
# ==============================================================================

@router.get("", response_model=List[schemas_bff.AutoOut])
async def listar_autos_bff(request: Request):
    """Obtiene la lista completa de autos desde el microservicio ms_autos."""
    client: httpx.AsyncClient = request.app.state.http_client
    auth_header = request.headers.get("authorization")
    headers = {"Authorization": auth_header} if auth_header else {}

    try:
        resp = await client.get(f"{MS_AUTOS_ROUTE}/autos", headers=headers)
        
        if resp.status_code != 200:
            detail = resp.json().get("detail", "Error al listar los autos.") if resp.headers.get("content-type") == "application/json" else "Error al listar los autos."
            raise HTTPException(status_code=resp.status_code, detail=detail)
            
        return resp.json()
        
    except httpx.RequestError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE, 
            detail=f"Microservicio de autos no disponible: {str(exc)}"
        )


@router.get("/{auto_id}", response_model=schemas_bff.AutoOut)
async def obtener_auto_por_id_bff(request: Request, auto_id: int):
    """Obtiene un auto específico por su ID."""
    client: httpx.AsyncClient = request.app.state.http_client
    auth_header = request.headers.get("authorization")
    headers = {"Authorization": auth_header} if auth_header else {}

    try:
        resp = await client.get(f"{MS_AUTOS_ROUTE}/autos/{auto_id}", headers=headers)
        
        if resp.status_code != 200:
            detail = resp.json().get("detail", "Auto no encontrado.") if resp.headers.get("content-type") == "application/json" else "Auto no encontrado."
            raise HTTPException(status_code=resp.status_code, detail=detail)
            
        return resp.json()
        
    except httpx.RequestError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE, 
            detail=f"Microservicio de autos no disponible: {str(exc)}"
        )


@router.post("", response_model=schemas_bff.AutoOut, status_code=status.HTTP_201_CREATED)
async def crear_auto_bff(
    request: Request,
    auto_in: schemas_bff.AutoCreate  # Asegúrate de tener este esquema en schemas.py del BFF
):
    """Crea un nuevo auto delegando la petición al microservicio."""
    client: httpx.AsyncClient = request.app.state.http_client
    auth_header = request.headers.get("authorization")
    headers = {"Authorization": auth_header} if auth_header else {}

    try:
        payload = auto_in.model_dump(mode="json")
        resp = await client.post(f"{MS_AUTOS_ROUTE}/autos", json=payload, headers=headers)
        
        if resp.status_code != status.HTTP_201_CREATED:
            detail = resp.json().get("detail", "Error al crear el auto.") if resp.headers.get("content-type") == "application/json" else "Error al crear el auto."
            raise HTTPException(status_code=resp.status_code, detail=detail)
            
        return resp.json()
        
    except httpx.RequestError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE, 
            detail=f"Microservicio de autos no disponible: {str(exc)}"
        )


@router.put("/{auto_id}", response_model=schemas_bff.AutoOut, status_code=status.HTTP_200_OK)
async def actualizar_auto_bff(
    request: Request,
    auto_id: int,
    auto_in: schemas_bff.AutoUpdate  # Asegúrate de tener este esquema en schemas.py del BFF
):
    """Actualiza un auto existente (método PUT implementado en el microservicio)."""
    client: httpx.AsyncClient = request.app.state.http_client
    auth_header = request.headers.get("authorization")
    headers = {"Authorization": auth_header} if auth_header else {}

    try:
        payload = auto_in.model_dump(mode="json", exclude_unset=True)
        resp = await client.put(f"{MS_AUTOS_ROUTE}/autos/{auto_id}", json=payload, headers=headers)
        
        if resp.status_code != status.HTTP_200_OK:
            detail = resp.json().get("detail", "Error al actualizar el auto.") if resp.headers.get("content-type") == "application/json" else "Error al actualizar el auto."
            raise HTTPException(status_code=resp.status_code, detail=detail)
            
        return resp.json()
        
    except httpx.RequestError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE, 
            detail=f"Microservicio de autos no disponible: {str(exc)}"
        )


@router.delete("/{auto_id}", status_code=status.HTTP_204_NO_CONTENT)
async def eliminar_auto_bff(request: Request, auto_id: int):
    """Elimina un auto por su ID."""
    client: httpx.AsyncClient = request.app.state.http_client
    auth_header = request.headers.get("authorization")
    headers = {"Authorization": auth_header} if auth_header else {}

    try:
        resp = await client.delete(f"{MS_AUTOS_ROUTE}/autos/{auto_id}", headers=headers)
        
        if resp.status_code != status.HTTP_204_NO_CONTENT:
            detail = resp.json().get("detail", "Error al eliminar el auto.") if resp.headers.get("content-type") == "application/json" else "Error al eliminar el auto."
            raise HTTPException(status_code=resp.status_code, detail=detail)
            
        return
        
    except httpx.RequestError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE, 
            detail=f"Microservicio de autos no disponible: {str(exc)}"
        )