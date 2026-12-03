FROM python:3.11-slim

WORKDIR /app

RUN pip install --no-cache-dir fastapi uvicorn sqlalchemy psycopg2-binary pydantic

COPY . .

# Dar permisos al entrypoint y usarlo como comando de arranque
RUN chmod +x entrypoint.sh
ENTRYPOINT ["./entrypoint.sh"]