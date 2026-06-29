import pickle
import faiss
import ollama

from utils.indexer import build_index
from utils.embedder import model
from utils.retriever import retrieve_context_rerank



# DYNAMIC DOCUMENT LOADING


def replace_document(
    file_path
):

    global index_cosine
    global filtered_chunks

    index_cosine, filtered_chunks = build_index(
        file_path
    )



# LOAD DEFAULT FAISS INDEX


index_cosine = faiss.read_index(
    "faiss_index.bin"
)



# LOAD DEFAULT CHUNKS


with open(
    "filtered_chunks.pkl",
    "rb"
) as f:

    filtered_chunks = pickle.load(f)



# PROMPT BUILDER


def build_prompt(
    query,
    chat_history
):

    context = retrieve_context_rerank(
        query=query,
        model=model,
        index_cosine=index_cosine,
        filtered_chunks=filtered_chunks,
        k=3
    )

    history = ""

    if chat_history:

        for message in chat_history[-6:]:

            history += (
                f"{message['role']}: "
                f"{message['content']}\n"
            )

    prompt = f"""
You are a helpful educational assistant.

Answer the user's question naturally.

Use only the information provided below.

Never mention:
- context
- retrieved context
- source material
- provided document
- retrieved chunks

Do not explain where the information came from.

Guidelines:

- Answer naturally.
- Adapt the level of detail based on the user's request.
- If the user asks for an explanation, explain in detail.
- If the user asks for a short answer, keep it concise.
- If the user asks for a list, use bullet points.
- If the answer is not available, respond:

"I could not find that information in the document."

Conversation History:
{history}

Information:
{context}

Question:
{query}

Answer:
"""

    return prompt



# RAG PIPELINE


def ask_rag(
    query,
    chat_history
):

    prompt = build_prompt(
        query,
        chat_history
    )

    response = ollama.chat(
        model="qwen3:4b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]