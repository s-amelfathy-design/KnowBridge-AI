
from functools import lru_cache
import numpy as np
import torch
from sentence_transformers import SentenceTransformer


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


@lru_cache(maxsize=1)
def load_embedding_model() -> SentenceTransformer:
    """Load and cache the sentence embedding model."""

    device = "cuda" if torch.cuda.is_available() else "cpu"

    print("=" * 60)
    print("KNOWBRIDGE AI - EMBEDDING MODEL")
    print("=" * 60)

    print(f"Model: {MODEL_NAME}")
    print(f"Device: {device}")

    model = SentenceTransformer(
        MODEL_NAME,
        device=device
    )

    print(
        "Embedding dimensions:",
        model.get_embedding_dimension()
    )

    print("[SUCCESS] Embedding model loaded successfully")
    print("=" * 60)

    return model


def generate_embeddings(
    texts: list[str],
    batch_size: int = 32
) -> np.ndarray:
    """Generate normalized embeddings for a list of texts."""

    if not isinstance(texts, list):
        raise TypeError("Texts must be a list")

    if any(not isinstance(text, str) for text in texts):
        raise TypeError("All texts must be strings")

    if any(not text.strip() for text in texts):
        raise ValueError("Texts must not contain empty strings")

    if (
        not isinstance(batch_size, int)
        or isinstance(batch_size, bool)
    ):
        raise TypeError("Batch size must be an integer")

    if batch_size <= 0:
        raise ValueError("Batch size must be greater than zero")

    model = load_embedding_model()

    if not texts:
        return np.empty(
            (0, model.get_embedding_dimension()),
            dtype=np.float32
        )

    embeddings = model.encode(
        texts,
        batch_size=batch_size,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=False
    )

    return embeddings


def cosine_similarity(
    vector_a: np.ndarray,
    vector_b: np.ndarray
) -> float:
    """Calculate cosine similarity between two vectors."""

    vector_a = np.asarray(vector_a, dtype=np.float64)
    vector_b = np.asarray(vector_b, dtype=np.float64)

    if vector_a.ndim != 1 or vector_b.ndim != 1:
        raise ValueError("Inputs must be one-dimensional vectors")

    if vector_a.shape != vector_b.shape:
        raise ValueError("Vectors must have the same dimensions")

    if not np.isfinite(vector_a).all():
        raise ValueError("Vector A contains invalid values")

    if not np.isfinite(vector_b).all():
        raise ValueError("Vector B contains invalid values")

    norm_a = np.linalg.norm(vector_a)
    norm_b = np.linalg.norm(vector_b)

    if norm_a == 0 or norm_b == 0:
        raise ValueError("Vectors must not have zero magnitude")

    similarity = np.dot(
        vector_a,
        vector_b
    ) / (norm_a * norm_b)

    return float(np.clip(similarity, -1.0, 1.0))


def calculate_adjacent_similarities(
    embeddings: np.ndarray
) -> list[float]:
    """Calculate similarity between consecutive embeddings."""

    if not isinstance(embeddings, np.ndarray):
        raise TypeError("Embeddings must be a NumPy array")

    if embeddings.ndim != 2:
        raise ValueError("Embeddings must be a 2D array")

    similarities = []

    for index in range(len(embeddings) - 1):

        similarity = cosine_similarity(
            embeddings[index],
            embeddings[index + 1]
        )

        similarities.append(similarity)

    return similarities


if __name__ == "__main__":
    model = load_embedding_model()
