#!/usr/bin/env bash
set -euo pipefail

echo "Waiting for Postgres..."
until docker exec $(docker ps -qf name=postgres) pg_isready -U ${POSTGRES_USER:-argo} >/dev/null 2>&1; do sleep 2; done

echo "Initializing PostGIS schema..."
docker exec $(docker ps -qf name=postgres) psql -U ${POSTGRES_USER:-argo} -d ${POSTGRES_DB:-floatchat} -c "CREATE EXTENSION IF NOT EXISTS postgis;"

echo "Installing backend Python dependencies (Poetry) if needed..."
docker exec $(docker ps -qf name=backend) bash -lc "if command -v poetry >/dev/null 2>&1; then poetry install --no-interaction --no-ansi || true; else echo 'Poetry not available inside backend image (already installed during build).'; fi"

echo "Creating MinIO bucket..."
docker run --rm --network host -e MC_HOST_local=http://${MINIO_ROOT_USER:-admin}:${MINIO_ROOT_PASSWORD:-admin12345}@localhost:9000 minio/mc:latest mb -p local/${S3_BUCKET:-float-data} || true

echo "Ensuring Milvus is reachable..."
python - <<'PY'
from pymilvus import connections
import os
host=os.getenv('MILVUS_HOST','127.0.0.1')
port=os.getenv('MILVUS_PORT','19530')
connections.connect(alias="default", host=host, port=port)
print("Milvus connected")
PY

echo "Create/ensure Milvus collection floatchat_corpus..."
python - <<'PY'
from pymilvus import connections, FieldSchema, CollectionSchema, DataType, Collection
connections.connect("default", host="127.0.0.1", port="19530")
name = "floatchat_corpus"
try:
    col = Collection(name)
    print("Collection exists")
except Exception:
    fields = [
        FieldSchema(name="id", dtype=DataType.INT64, is_primary=True, auto_id=True),
        FieldSchema(name="text", dtype=DataType.VARCHAR, max_length=2048),
        FieldSchema(name="vector", dtype=DataType.FLOAT_VECTOR, dim=384),
    ]
    schema = CollectionSchema(fields, description="FloatChat embeddings")
    col = Collection(name, schema)
    print("Collection created")
PY

echo "Starting Prefect agent (detached)"
docker exec -d $(docker ps -qf name=prefect) bash -lc "prefect config view >/dev/null 2>&1; prefect agent start -q default" || true

echo "Done."


