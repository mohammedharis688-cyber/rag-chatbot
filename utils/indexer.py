import pickle
import faiss

from utils.loader import load_document
from utils.cleaner import (
    detect_repeated_patterns,
    clean_page_v6,
    reconstruct_text
)
from utils.chunker import semantic_chunk
from utils.embedder import (
    model,
    create_embeddings,
    create_faiss_index
)



# BUILD RAG INDEX


def build_index(file_path):

    documents = load_document(
        file_path
    )

    headers = detect_repeated_patterns(
        documents,
        position="top"
    )

    footers = detect_repeated_patterns(
        documents,
        position="bottom"
    )

    final_documents = []

    for doc in documents:

        cleaned = clean_page_v6(
            doc,
            headers,
            footers
        )

        cleaned["content"] = reconstruct_text(
            cleaned["content"]
        )

        final_documents.append(
            cleaned
        )

    clean_chunks = []

    for doc in final_documents:

        chunks = semantic_chunk(
            doc,
            model,
            threshold=0.5
        )

        clean_chunks.extend(
            chunks
        )

    filtered_chunks = []

    for chunk in clean_chunks:

        if len(
            chunk["content"].split()
        ) < 15:

            continue

        filtered_chunks.append(
            chunk
        )

    embeddings = create_embeddings(
        filtered_chunks
    )

    index = create_faiss_index(
        embeddings
    )

    return (
        index,
        filtered_chunks
    )