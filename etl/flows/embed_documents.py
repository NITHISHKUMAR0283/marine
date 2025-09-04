from typing import List

from prefect import flow, task
from sentence_transformers import SentenceTransformer
from pymilvus import connections, Collection, FieldSchema, CollectionSchema, DataType


@task
def load_model() -> SentenceTransformer:
    return SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


@task
def ensure_collection(name: str, dim: int) -> str:
    connections.connect(alias="default", host="milvus", port="19530")
    if name in [c.name for c in Collection.list()]:
        return name
    fields = [
        FieldSchema(name="id", dtype=DataType.INT64, is_primary=True, auto_id=True),
        FieldSchema(name="text", dtype=DataType.VARCHAR, max_length=2048),
        FieldSchema(name="vector", dtype=DataType.FLOAT_VECTOR, dim=dim),
    ]
    schema = CollectionSchema(fields=fields, description="FloatChat text embeddings")
    Collection(name, schema)
    return name


@task
def insert_texts(collection_name: str, texts: List[str], model: SentenceTransformer) -> int:
    col = Collection(collection_name)
    vectors = model.encode(texts, normalize_embeddings=True).tolist()
    mr = col.insert([texts, vectors])
    col.flush()
    return len(texts)


@flow
def embed_corpus(collection_name: str = "floatchat_corpus"):
    model = load_model()
    ensure_collection(collection_name, 384)
    texts = ["ARGO float 1 near SF", "ARGO float 2 near LA"]
    insert_texts(collection_name, texts, model)


if __name__ == "__main__":
    embed_corpus()


