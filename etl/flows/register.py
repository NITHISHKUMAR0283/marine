from prefect import flow
from .ingest_zarr_parquet import ingest_example
from .embed_documents import embed_corpus


@flow
def register():
    # Simple run to ensure flows execute; in real deployments create deployments
    ingest_example()
    embed_corpus()


if __name__ == "__main__":
    register()


