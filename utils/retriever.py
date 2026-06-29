import numpy as np
import faiss

from sentence_transformers import CrossEncoder
from rank_bm25 import BM25Okapi



# RERANKER MODEL


reranker = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)



# BM25


def create_bm25(filtered_chunks):

    tokenized_chunks = [
        chunk["content"].lower().split()
        for chunk in filtered_chunks
    ]

    return BM25Okapi(
        tokenized_chunks
    )


def bm25_search(
    query,
    bm25,
    k=10
):

    tokens = query.lower().split()

    scores = bm25.get_scores(
        tokens
    )

    top_indices = np.argsort(
        scores
    )[-k:][::-1]

    return top_indices



# RETRIEVE + RERANK


def retrieve_context_rerank(
    query,
    model,
    index_cosine,
    filtered_chunks,
    k=3
):

    query_embedding = model.encode(
        [query]
    )

    query_embedding = np.array(
        query_embedding,
        dtype=np.float32
    )

    faiss.normalize_L2(
        query_embedding
    )

    scores, indices = index_cosine.search(
        query_embedding,
        10
    )

    candidates = []

    for idx in indices[0]:

        if idx == -1:
            continue

        candidates.append(
            filtered_chunks[idx]
        )

    pairs = [
        (
            query,
            chunk["content"]
        )
        for chunk in candidates
    ]

    rerank_scores = reranker.predict(
        pairs
    )

    ranked = sorted(
        zip(
            candidates,
            rerank_scores
        ),
        key=lambda x: x[1],
        reverse=True
    )

    contexts = []

    for chunk, score in ranked[:k]:

        contexts.append(
            f"""
SOURCE: {chunk['source']}
PAGE: {chunk['page']}

{chunk['content']}
"""
        )

    return "\n\n".join(
        contexts
    )