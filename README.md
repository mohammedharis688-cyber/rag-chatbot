# 🤖 Local RAG Chatbot using Ollama & FAISS

A Retrieval-Augmented Generation (RAG) chatbot that answers questions from user-uploaded **PDF** and **DOCX** documents using semantic search, vector retrieval, and a **locally hosted Large Language Model**.

The application performs intelligent document preprocessing, semantic chunking, dense embedding generation, FAISS-based retrieval, CrossEncoder reranking, and response generation using **Qwen3** running locally through **Ollama**. Built with **Python** and **Streamlit**, the entire system operates offline after the required models are downloaded, ensuring privacy and eliminating dependency on cloud APIs.

---

## ✨ Features

- 📄 Upload and chat with **PDF** and **DOCX** documents
- 🧹 Automatic document preprocessing and text cleaning
- ✂️ Semantic chunking to preserve contextual meaning
- 🧠 Dense vector embeddings using Sentence Transformers
- ⚡ Fast semantic retrieval with FAISS
- 🎯 CrossEncoder reranking for improved retrieval accuracy
- 🤖 Local response generation using **Qwen3** via **Ollama**
- 💬 ChatGPT-like conversational interface built with Streamlit
- 📝 Multi-turn conversation history within a chat session
- 🔄 Dynamic document replacement without restarting the application
- 🔒 Fully offline operation after model installation


## 🏗️ System Architecture

```mermaid
flowchart TD

    A["📄 Upload PDF / DOCX"]
    --> B["📑 Text Extraction<br/>(PyMuPDF / python-docx)"]

    B --> C["🧹 Text Cleaning<br/>Header & Footer Removal<br/>Paragraph Reconstruction"]

    C --> D["✂️ Semantic Chunking"]

    D --> E["🧠 Embedding Generation<br/>all-MiniLM-L6-v2"]

    E --> F["🗄️ FAISS Vector Database"]

    G["❓ User Query"]
    --> H["🔍 Query Embedding"]

    H --> I["🔎 Semantic Retrieval"]

    F --> I

    I --> J["🎯 CrossEncoder Reranking"]

    J --> K["📝 Prompt Construction<br/>+ Chat History"]

    K --> L["🤖 Qwen3 via Ollama"]

    L --> M["💬 Generated Response"]
```

## 🔍 Workflow

1. Upload a PDF or DOCX document through the Streamlit interface.
2. Extract and clean the document text by removing repeated headers, footers, page numbers, and unnecessary whitespace.
3. Split the cleaned text into semantically meaningful chunks.
4. Generate dense vector embeddings using the **all-MiniLM-L6-v2** embedding model.
5. Store the embeddings in a **FAISS** vector database for efficient similarity search.
6. Convert the user's question into an embedding using the same model.
7. Retrieve the most relevant document chunks using semantic similarity.
8. Improve retrieval quality using a **CrossEncoder** reranker.
9. Construct a prompt containing the retrieved context, conversation history, and user query.
10. Generate the final response locally using **Qwen3** through **Ollama**.

---

## 🛠️ Tech Stack

| Category | Technologies |
|----------|--------------|
| **Programming Language** | Python |
| **Frontend** | Streamlit |
| **Large Language Model** | Qwen3:4B (Ollama) |
| **Embedding Model** | all-MiniLM-L6-v2 |
| **Vector Database** | FAISS |
| **Reranker** | cross-encoder/ms-marco-MiniLM-L-6-v2 |
| **Document Processing** | PyMuPDF (fitz), python-docx |
| **Text Processing** | NLTK |
| **Machine Learning** | Sentence Transformers |
| **Similarity Search** | Cosine Similarity (Scikit-Learn) |
| **Data Processing** | NumPy |
| **Metadata Storage** | Pickle |



````markdown
---

## 📂 Project Structure

```text
local-rag-chatbot-ollama/
│
├── app.py                     # Streamlit frontend
├── rag_backend.py             # Core RAG pipeline
├── requirements.txt
├── README.md
│
├── utils/
│   ├── loader.py              # PDF & DOCX loader
│   ├── cleaner.py             # Text preprocessing
│   ├── chunker.py             # Semantic chunking
│   ├── embedder.py            # Embedding generation
│   ├── indexer.py             # FAISS indexing
│   └── retriever.py           # Retrieval & reranking
│
├── Data/
├── uploads/
└── Jupyter Notebooks/
````

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/mohammedharis688-cyber/local-rag-chatbot-ollama.git

cd local-rag-chatbot-ollama
```

### 2. Create a virtual environment

```bash
conda create -n rag python=3.11

conda activate rag
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Download and install Ollama from:

https://ollama.com/

Pull the required model:

```bash
ollama pull qwen3:4b
```

### 5. Launch the application

```bash
streamlit run app.py
```

---

## 📸 Screenshots

### Home Page

![Home](images/home.png)

### Upload Document

![Upload](images/upload.png)

### Chat Interface

![Chat](images/chat1.png)

![Chat](images/chat2.png)
---

## 🎯 Current Features

* PDF Upload
* DOCX Upload
* Automatic Text Cleaning
* Header & Footer Removal
* Paragraph Reconstruction
* Semantic Chunking
* Dense Embeddings
* FAISS Vector Search
* CrossEncoder Reranking
* Local LLM Inference
* Chat History
* Dynamic Document Replacement
* Streamlit User Interface

---

## 🚀 Future Improvements

* Support multiple documents simultaneously
* Persistent vector database
* User authentication
* Citation highlighting
* Streaming LLM responses
* Hybrid Search (BM25 + Dense Retrieval)
* Docker support
* Cloud deployment

---

## 📚 Learning Outcomes

This project provided hands-on experience with:

* Retrieval-Augmented Generation (RAG)
* Large Language Models
* Vector Databases
* FAISS
* Sentence Embeddings
* CrossEncoder Reranking
* Prompt Engineering
* Semantic Search
* Streamlit
* Ollama
* Document Processing

---

## 📄 License

This project is intended for educational and learning purposes.

---

## 👨‍💻 Author

**Mohammed Haris N**

Computer Science Student

SSN College of Engineering

```
```
