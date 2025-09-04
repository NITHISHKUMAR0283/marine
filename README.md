# FloatChat Monorepo

FloatChat is an AI-powered conversational interface for ARGO Ocean Data Discovery and Visualization. This monorepo provides a production-ready scaffold with backend APIs, ETL/orchestration, frontend visualization, dashboards, and infrastructure-as-code.

## Features
- FastAPI backend with RAG pipeline stubs (LangChain + LlamaIndex) and embedding services (Sentence-Transformers)
- Vector search via Milvus (prod) or FAISS (dev)
- Geospatial indexing with H3; Postgres + PostGIS for relational/geo metadata
- Data lakehouse ready: Zarr/Parquet on S3 (MinIO locally), DuckDB/Trino query layers, Delta/Iceberg placeholders
- Prefect flows for ETL and orchestration
- React + TypeScript frontend with Deck.gl + Mapbox visualization and chatbot UI
- Streamlit dashboard for float data exploration
- Docker Compose for local dev; Terraform skeleton for cloud

## Quickstart (Local)

1) Prerequisites
- Docker Desktop 4+
- Node 18+

2) Environment
```bash
cp .env.example .env
# Edit secrets as needed
```

3) Build and start
```bash
docker compose up -d --build
./setup.sh
```

4) Services
- Backend API: http://localhost:8000
- Frontend: http://localhost:5173
- Streamlit Dashboard: http://localhost:8501
- MinIO Console: http://localhost:9001 (admin / password from .env)
- Postgres: localhost:5432
- Milvus: localhost:19530
- Prefect UI: http://localhost:4200

### Windows one-liner setup

Run this PowerShell script which will:
- Create a `.env` populated with your keys
- Bring up Docker services
- Initialize PostGIS, MinIO bucket, Milvus collection
- Start a Prefect agent

```powershell
cd scripts
./setup_win.ps1 -GroqKey "<YOUR_GROQ_KEY>" -MapboxToken "<YOUR_MAPBOX_TOKEN>"
```

## Repository Structure
```
backend/              # FastAPI app, RAG & embeddings services
etl/                  # Ingestion pipelines and Prefect flows
frontend/             # React + TypeScript web app
dashboards/           # Streamlit dashboard
infrastructure/       # Terraform skeleton for cloud deployment
notebooks/            # Example notebooks for ingestion & queries
docker-compose.yml    # Local stack
setup.sh              # Initialize DBs, buckets, collections, Prefect
```

## Development

Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Frontend
```bash
cd frontend
npm install
npm run dev
```

Streamlit
```bash
cd dashboards/streamlit_app
pip install -r requirements.txt
streamlit run app.py
```

## Notes
- This scaffold includes placeholders for Trino, Spark, Flink/Kafka, Prometheus/Grafana, and ELK integrations. Uncomment or extend in `docker-compose.yml` and `infrastructure/terraform` as needed.
- For MCP integrations, see `backend/app/services/mcp_client.py`.


