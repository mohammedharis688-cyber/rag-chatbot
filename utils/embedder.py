import faiss
import numpy as np

from sentence_transformers import SentenceTransformer



# EMBEDDING MODEL


model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)



# CREATE EMBEDDINGS


def create_embeddings(filtered_chunks):

    chunk_texts = [
        chunk["content"]
        for chunk in filtered_chunks
    ]

    embeddings = model.encode(
        chunk_texts,
        show_progress_bar=True
    )

    embeddings = np.array(
        embeddings,
        dtype=np.float32
    )

    faiss.normalize_L2(
        embeddings
    )

    return embeddings



# CREATE FAISS INDEX


def create_faiss_index(
    embeddings
):

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(
        dimension
    )

    index.add(
        embeddings
    )

    return index



# SAVE INDEX


def save_faiss_index(
    index,
    path="faiss_index.bin"
):

    faiss.write_index(
        index,
        path
    )



# LOAD INDEX


def load_faiss_index(
    path="faiss_index.bin"
):

    return faiss.read_index(
        path
    )