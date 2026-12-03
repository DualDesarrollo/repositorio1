#!/bin/sh
set -e

echo "=== Iniciando contenedor y verificando base de datos ==="
python3 setup_db.py

echo "🚀 Iniciando servidor Uvicorn..."
exec uvicorn main:app --host 0.0.0.0 --port 8000