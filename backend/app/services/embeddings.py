from __future__ import annotations

from typing import List
from sentence_transformers import SentenceTransformer


class EmbeddingService:
    """Sentence-Transformers embedding service (singleton-ish)."""

    _model: SentenceTransformer | None = None

    @classmethod
    def get_model(cls) -> SentenceTransformer:
        if cls._model is None:
            cls._model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
        return cls._model

    def embed(self, texts: List[str]) -> List[List[float]]:
        model = self.get_model()
        vecs = model.encode(texts, normalize_embeddings=True).tolist()
        return vecs


