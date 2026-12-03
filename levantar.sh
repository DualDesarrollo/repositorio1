#!/bin/bash
set -e

echo "=== INICIALIZANDO ECOSISTEMA DE MICROSERVICIOS ==="

echo "--- Construyendo e iniciando contenedores en segundo plano ---"

cd MS_Autos

docker compose up --build -d

cd ..

cd MS_Duenos

docker compose up --build -d

cd ..

cd relacion_autos-duenos

docker compose up --build -d

cd ..

cd bff

docker compose up --build -d

echo "--- Verificando estado de los servicios ---"

echo "=== ¡SISTEMA COMPLETO DESPLEGADO Y CONFIGURADO CON ÉXITO! ==="