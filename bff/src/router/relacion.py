import os
import asyncio
import httpx
import logging
from fastapi import APIRouter, HTTPException, Query, Request, status
from typing import List, Optional

# Importación ajustada a la estructura de archivos local del proyecto
# Cámbiala por esta línea:
from src import schemas as schemas_bff

router = APIRouter(prefix="/relaciones-vehiculares", tags=["BFF Relaciones Autos y Dueños"])
logger = logging.getLogger("bff.routers.relaciones")

# ==============================================================================
# CONFIGURACIÓN DE URLS DE LOS MICROSERVICIOS
# ==============================================================================
MS_AUTOS_ROUTE = os.getenv("MS_AUTOS_URL", "http://ms_autos:8000").rstrip("/")
MS_DUENOS_ROUTE = os.getenv("MS_DUENOS_URL", "http://ms_duenos:8000").rstrip("/")
MS_RELACIONES_ROUTE = os.getenv("MS_RELACIONES_URL", "http://ms_relacion:8000").rstrip("/")

# ==============================================================================
# FUNCIÓN AUXILIAR DE HIDRATACIÓN (ORQUESTACIÓN ASÍNCRONA)
# ==============================================================================
async def hidratar_relacion_auto_dueno(
    relacion: dict, 
    headers: dict, 
    client: httpx.AsyncClient
) -> schemas_bff.RelacionAutosDuenosOutBFF:
    """
    Toma una relación pura y consulta en paralelo al MS de Autos y al MS de Dueños 
    para enriquecer la respuesta utilizando las claves correctas de los diccionarios.
    """
    # Mapeo correcto de las claves devueltas por ms_relacion (auto_id y dueno_id)
    id_auto = relacion.get("auto_id") or relacion.get("id_auto")
    id_dueno = relacion.get("dueno_id") or relacion.get("id_dueno")
    relacion_id = relacion.get("id") or relacion.get("id_relacion")

    # Funciones seguras para obtener los datos evitando peticiones con ID None
    async def obtener_auto() -> dict:
        if id_auto is None:
            return {}
        try:
            r = await client.get(f"{MS_AUTOS_ROUTE}/autos/{id_auto}", headers=headers)
            if r.status_code != 200:
                logger.warning(f"Microservicio ms_autos retornó código {r.status_code}. Detalle: {r.text}")
                return {}
            return r.json()
        except Exception as e:
            logger.error(f"Fallo de red al conectar con ms_autos: {str(e)}")
            return {}

    async def obtener_dueno() -> dict:
        if id_dueno is None:
            return {}
        try:
            r = await client.get(f"{MS_DUENOS_ROUTE}/duenos/{id_dueno}", headers=headers)
            if r.status_code != 200:
                logger.warning(f"Microservicio ms_duenos retornó código {r.status_code}. Detalle: {r.text}")
                return {}
            return r.json()
        except Exception as e:
            logger.error(f"Fallo de red al conectar con ms_duenos: {str(e)}")
            return {}

    # Ejecutamos las peticiones en paralelo de forma segura
    auto_data, dueno_data = await asyncio.gather(obtener_auto(), obtener_dueno())

    return schemas_bff.RelacionAutosDuenosOutBFF(
        id=relacion_id if relacion_id is not None else 0,
        auto=schemas_bff.AutoOut(
            id=id_auto if id_auto is not None else 0,
            marca=auto_data.get("marca", "Desconocida"),
            modelo=auto_data.get("modelo", "Desconocido"),
            placa=auto_data.get("placa", "SIN-PLACA")
        ),
        dueno=schemas_bff.DuenoOut(
            id=id_dueno if id_dueno is not None else 0,
            nombre=dueno_data.get("nombre", "No disponible"),
            apellido_paterno=dueno_data.get("apellido_paterno", "No disponible"),
            apellido_materno=dueno_data.get("apellido_materno", "No disponible")
        )
    )

# ==============================================================================
# ENDPOINTS DEL BFF
# ==============================================================================
@router.get("", response_model=schemas_bff.RelacionAutosDuenosPaginatedOut)
async def listar_todas_las_relaciones(
    request: Request,
    limit: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0)
):
    client: httpx.AsyncClient = request.app.state.http_client
    
    auth_header = request.headers.get("authorization")
    headers = {"Authorization": auth_header} if auth_header else {}
    
    params = {"limit": limit, "offset": offset}
    
    try:
        resp = await client.get(f"{MS_RELACIONES_ROUTE}/asignaciones", params=params, headers=headers)
        if resp.status_code != 200:
            raise HTTPException(status_code=resp.status_code, detail="Error al recuperar las relaciones desde el microservicio.")
    except httpx.RequestError as exc:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=f"Microservicio de relaciones no disponible: {str(exc)}")

    resultado_json = resp.json()
    lista_puros = resultado_json.get("data", [])
    total_registros = resultado_json.get("total", len(lista_puros))

    tareas_hidratacion = [hidratar_relacion_auto_dueno(rel, headers, client) for rel in lista_puros]
    resultados_hidratados = await asyncio.gather(*tareas_hidratacion)

    return schemas_bff.RelacionAutosDuenosPaginatedOut(
        total=total_registros,
        limit=limit,
        offset=offset,
        data=resultados_hidratados
    )

@router.post("", response_model=schemas_bff.RelacionAutosDuenosOutBFF, status_code=status.HTTP_201_CREATED)
async def crear_relacion(
    request: Request,
    relacion_in: schemas_bff.RelacionAutosDuenosCreateBFF
):
    """Crea una relación utilizando IDs que ya existen previamente."""
    client: httpx.AsyncClient = request.app.state.http_client
    auth_header = request.headers.get("authorization")
    headers = {"Authorization": auth_header} if auth_header else {}

    try:
        payload = relacion_in.model_dump(mode="json")
        resp = await client.post(f"{MS_RELACIONES_ROUTE}/asignaciones", json=payload, headers=headers)
        
        if resp.status_code != status.HTTP_201_CREATED:
            detail = resp.json().get("detail", "Error al crear la relación.") if resp.headers.get("content-type") == "application/json" else "Error al crear la relación."
            raise HTTPException(status_code=resp.status_code, detail=detail)
        
        relacion_creada = resp.json()
        return await hidratar_relacion_auto_dueno(relacion_creada, headers, client)
        
    except httpx.RequestError as exc:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=f"Microservicio de relaciones no disponible: {str(exc)}")
  
@router.patch("/{id_relacion}", response_model=schemas_bff.RelacionAutosDuenosOutBFF, status_code=status.HTTP_200_OK)
async def modificar_relacion(
    request: Request,
    id_relacion: int,
    relacion_in: schemas_bff.RelacionAutosDuenosUpdateBFF
):
    client: httpx.AsyncClient = request.app.state.http_client
    auth_header = request.headers.get("authorization")
    headers = {"Authorization": auth_header} if auth_header else {}

    try:
        payload = relacion_in.model_dump(mode="json", exclude_unset=True)
        resp = await client.patch(f"{MS_RELACIONES_ROUTE}/asignaciones/{id_relacion}", json=payload, headers=headers)
        
        if resp.status_code != status.HTTP_200_OK:
            detail = resp.json().get("detail", "Error al modificar la relación.") if resp.headers.get("content-type") == "application/json" else "Error al modificar la relación."
            raise HTTPException(status_code=resp.status_code, detail=detail)
            
        relacion_actualizada = resp.json()
        return await hidratar_relacion_auto_dueno(relacion_actualizada, headers, client)
        
    except httpx.RequestError as exc:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=f"Microservicio de relaciones no disponible: {str(exc)}")

@router.delete("/{id_relacion}", status_code=status.HTTP_204_NO_CONTENT)
async def eliminar_relacion(
    request: Request,
    id_relacion: int
):
    client: httpx.AsyncClient = request.app.state.http_client
    auth_header = request.headers.get("authorization")
    headers = {"Authorization": auth_header} if auth_header else {}

    try:
        resp = await client.delete(f"{MS_RELACIONES_ROUTE}/asignaciones/{id_relacion}", headers=headers)
        
        if resp.status_code != status.HTTP_204_NO_CONTENT:
            detail = resp.json().get("detail", "Error al eliminar la relación.") if resp.headers.get("content-type") == "application/json" else "Error al eliminar la relación."
            raise HTTPException(status_code=resp.status_code, detail=detail)
            
        return
    except httpx.RequestError as exc:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=f"Microservicio de relaciones no disponible: {str(exc)}")