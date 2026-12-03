#!/bin/bash
set -e

echo "=== DETENIENDO ECOSISTEMA COMPLETO ==="

echo "--- Deteniendo contenedores y limpiando volúmenes de datos ---"

cd bff
docker compose down -v
cd ..

cd relacion_autos-duenos
docker compose down -v
cd ..

cd MS_Duenos
docker compose down -v
cd ..

cd MS_Autos
docker compose down -v

echo "=== ECOSISTEMA LIMPIO Y APAGADO ==="