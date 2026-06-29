from nltk.tokenize import sent_tokenize
from sklearn.metrics.pairwise import cosine_similarity

# SEMANTIC CHUNKING

def semantic_chunk(
    document,
    model,
    threshold=0.25
):

    sentences = sent_tokenize(
        document["content"]
    )

    if len(sentences) == 0:

        return []

    embeddings = model.encode(
        sentences
    )

    chunks = []

    current_chunk = [
        sentences[0]
    ]

    for i in range(
        len(sentences) - 1
    ):

        similarity = cosine_similarity(
            [embeddings[i]],
            [embeddings[i + 1]]
        )[0][0]

        if similarity < threshold:

            chunks.append(
                {
                    "source": document["source"],
                    "page": document["page"],
                    "content": " ".join(
                        current_chunk
                    )
                }
            )

            current_chunk = [
                sentences[i + 1]
            ]

        else:

            current_chunk.append(
                sentences[i + 1]
            )

    if current_chunk:

        chunks.append(
            {
                "source": document["source"],
                "page": document["page"],
                "content": " ".join(
                    current_chunk
                )
            }
        )

    return chunks