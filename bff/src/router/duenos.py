import os
import httpx
import logging
from fastapi import APIRouter, HTTPException, Request, status
from typing import List

from .. import schemas as schemas_bff

router = APIRouter(prefix="/duenos", tags=["BFF Dueños"])
logger = logging.getLogger("bff.routers.duenos")

# ==============================================================================
# CONFIGURACIÓN DE URL DEL MICROSERVICIO DE DUEÑOS
# ==============================================================================
MS_DUENOS_ROUTE = os.getenv("MS_DUENOS_URL", "http://ms_duenos:8000").rstrip("/")

# ==============================================================================
# ENDPOINTS DEL BFF PARA DUEÑOS
# ==============================================================================

@router.get("", response_model=List[schemas_bff.DuenoOut])
async def listar_duenos_bff(request: Request):
    """Obtiene la lista completa de dueños desde el microservicio ms_duenos."""
    client: httpx.AsyncClient = request.app.state.http_client
    auth_header = request.headers.get("authorization")
    headers = {"Authorization": auth_header} if auth_header else {}

    try:
        resp = await client.get(f"{MS_DUENOS_ROUTE}/duenos", headers=headers)
        
        if resp.status_code != 200:
            detail = resp.json().get("detail", "Error al listar los dueños.") if resp.headers.get("content-type") == "application/json" else "Error al listar los dueños."
            raise HTTPException(status_code=resp.status_code, detail=detail)
            
        return resp.json()
        
    except httpx.RequestError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE, 
            detail=f"Microservicio de dueños no disponible: {str(exc)}"
        )


@router.get("/{dueno_id}", response_model=schemas_bff.DuenoOut)
async def obtener_dueno_por_id_bff(request: Request, dueno_id: int):
    """Obtiene un dueño específico por su ID."""
    client: httpx.AsyncClient = request.app.state.http_client
    auth_header = request.headers.get("authorization")
    headers = {"Authorization": auth_header} if auth_header else {}

    try:
        resp = await client.get(f"{MS_DUENOS_ROUTE}/duenos/{dueno_id}", headers=headers)
        
        if resp.status_code != 200:
            detail = resp.json().get("detail", "Dueño no encontrado.") if resp.headers.get("content-type") == "application/json" else "Dueño no encontrado."
            raise HTTPException(status_code=resp.status_code, detail=detail)
            
        return resp.json()
        
    except httpx.RequestError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE, 
            detail=f"Microservicio de dueños no disponible: {str(exc)}"
        )


@router.post("", response_model=schemas_bff.DuenoOut, status_code=status.HTTP_201_CREATED)
async def crear_dueno_bff(
    request: Request,
    dueno_in: schemas_bff.DuenoCreate  # Esquema equivalente para la creación en el BFF
):
    """Crea un nuevo dueño delegando la petición al microservicio."""
    client: httpx.AsyncClient = request.app.state.http_client
    auth_header = request.headers.get("authorization")
    headers = {"Authorization": auth_header} if auth_header else {}

    try:
        payload = dueno_in.model_dump(mode="json")
        resp = await client.post(f"{MS_DUENOS_ROUTE}/duenos", json=payload, headers=headers)
        
        if resp.status_code != status.HTTP_201_CREATED:
            detail = resp.json().get("detail", "Error al crear el dueño.") if resp.headers.get("content-type") == "application/json" else "Error al crear el dueño."
            raise HTTPException(status_code=resp.status_code, detail=detail)
            
        return resp.json()
        
    except httpx.RequestError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE, 
            detail=f"Microservicio de dueños no disponible: {str(exc)}"
        )


@router.put("/{dueno_id}", response_model=schemas_bff.DuenoOut, status_code=status.HTTP_200_OK)
async def actualizar_dueno_bff(
    request: Request,
    dueno_id: int,
    dueno_in: schemas_bff.DuenoUpdate  # Esquema equivalente para la actualización en el BFF
):
    """Actualiza un dueño existente (método PUT implementado en el microservicio)."""
    client: httpx.AsyncClient = request.app.state.http_client
    auth_header = request.headers.get("authorization")
    headers = {"Authorization": auth_header} if auth_header else {}

    try:
        payload = dueno_in.model_dump(mode="json", exclude_unset=True)
        resp = await client.put(f"{MS_DUENOS_ROUTE}/duenos/{dueno_id}", json=payload, headers=headers)
        
        if resp.status_code != status.HTTP_200_OK:
            detail = resp.json().get("detail", "Error al actualizar el dueño.") if resp.headers.get("content-type") == "application/json" else "Error al actualizar el dueño."
            raise HTTPException(status_code=resp.status_code, detail=detail)
            
        return resp.json()
        
    except httpx.RequestError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE, 
            detail=f"Microservicio de dueños no disponible: {str(exc)}"
        )


@router.delete("/{dueno_id}", status_code=status.HTTP_204_NO_CONTENT)
async def eliminar_dueno_bff(request: Request, dueno_id: int):
    """Elimina un dueño por su ID."""
    client: httpx.AsyncClient = request.app.state.http_client
    auth_header = request.headers.get("authorization")
    headers = {"Authorization": auth_header} if auth_header else {}

    try:
        resp = await client.delete(f"{MS_DUENOS_ROUTE}/duenos/{dueno_id}", headers=headers)
        
        if resp.status_code != status.HTTP_204_NO_CONTENT:
            detail = resp.json().get("detail", "Error al eliminar el dueño.") if resp.headers.get("content-type") == "application/json" else "Error al eliminar el dueño."
            raise HTTPException(status_code=resp.status_code, detail=detail)
            
        return
        
    except httpx.RequestError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE, 
            detail=f"Microservicio de dueños no disponible: {str(exc)}"
        )