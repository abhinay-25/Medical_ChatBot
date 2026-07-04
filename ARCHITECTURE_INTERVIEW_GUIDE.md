# AI Medical Assistant - Architecture and Interview Guide

## Project Summary

This project is a Retrieval-Augmented Generation (RAG) medical assistant that lets users upload PDF documents and ask natural-language questions over the uploaded knowledge base.

The system has two main parts:

- A FastAPI backend that handles PDF ingestion, embedding, vector storage, retrieval, and answer generation.
- A Streamlit frontend that provides the upload UI, chat UI, and history display.

The backend uses Pinecone as the vector database, Google Generative AI embeddings for vector creation, and Groq-hosted Llama 3 for answer generation.

## High-Level Architecture

```mermaid
flowchart LR
    U[User] --> UI[Streamlit Client]
    UI -->|Upload PDFs| API[FastAPI Backend]
    UI -->|Ask Question| API

    API --> P[PDF Loader]
    P --> S[Text Splitter]
    S --> E[Google Generative AI Embeddings]
    E --> V[Pinecone Vector DB]

    Q[User Query] --> QE[Query Embedding]
    QE --> V
    V --> R[Top-K Retrieved Chunks]
    R --> L[Groq Llama 3 + LangChain QA Chain]
    L --> A[Final Answer]
    A --> UI
```

## End-to-End Data Flow

### 1. PDF Upload Flow

1. The user uploads one or more PDFs in the Streamlit sidebar.
2. The frontend sends the files to the FastAPI `/upload_pdfs/` endpoint.
3. The backend saves the files under `server/uploaded_docs/`.
4. Each PDF is loaded using `PyPDFLoader`.
5. The document text is split into overlapping chunks using `RecursiveCharacterTextSplitter`.
6. Each chunk is embedded using `GoogleGenerativeAIEmbeddings`.
7. The resulting vectors are inserted into Pinecone with metadata.

### 2. Question Answering Flow

1. The user types a question in the Streamlit chat UI.
2. The frontend posts the question to the FastAPI `/ask/` endpoint.
3. The backend embeds the question using the same embedding model.
4. Pinecone retrieves the most relevant chunks using vector similarity search.
5. The retrieved chunks are wrapped as LangChain `Document` objects.
6. A `RetrievalQA` chain combines the retrieved context with Groq's Llama 3 model.
7. The answer is returned to the frontend and shown in the chat UI.

## Backend Architecture

### Entry Point

- [server/main.py](server/main.py) creates the FastAPI app.
- CORS is enabled for all origins.
- A custom exception middleware is attached.
- Two routers are registered:
  - `/upload_pdfs/`
  - `/ask/`
- The root route redirects to `/docs`.

### Routes

#### `upload_pdfs.py`

- Accepts uploaded PDF files.
- Calls `load_vectorstore(files)`.
- Returns a success response if ingestion completes.

#### `ask_question.py`

- Accepts a form field named `question`.
- Builds a Pinecone index client.
- Embeds the user query.
- Retrieves top-k matches.
- Converts matches into LangChain documents.
- Runs the retrieval QA chain and returns the answer.

### Core Modules

#### `load_vectorstore.py`

Responsibilities:

- Load environment variables from `.env`.
- Configure Pinecone.
- Create the Pinecone index if it does not exist.
- Read PDF files from disk.
- Split text into chunks.
- Embed each chunk.
- Upsert the embeddings into Pinecone.

Key implementation details:

- Embedding model: `gemini-embedding-2-preview`
- Embedding API version: `v1`
- Output dimensionality: `768`
- Pinecone index dimension: `768`
- Similarity metric: `dotproduct`

#### `llm.py`

Responsibilities:

- Load the Groq API key from environment variables.
- Build a `PromptTemplate` that instructs the model to answer only from context.
- Create a `RetrievalQA` chain using `ChatGroq`.

Key implementation details:

- Model: `llama3-70b-8192`
- Prompt style: medical assistant, context-only answers, no hallucination
- Chain type: `stuff`

#### `query_handlers.py`

Responsibilities:

- Run the QA chain.
- Format the returned result into a response object.
- Return answer text and source metadata.

## Frontend Architecture

### Entry Point

- [client/app.py](client/app.py) sets up the Streamlit page.
- It renders three UI sections:
  - file upload
  - chat window
  - history download

### Components

#### `upload.py`

- Provides the PDF upload control in the sidebar.
- Calls the backend upload API.
- Displays success or error messages.

#### `chatUI.py`

- Displays previous messages from `st.session_state`.
- Accepts a new user question.
- Sends the question to the backend.
- Displays the assistant response.

#### `history_download.py`

- Handles conversation history download behavior.
- Keeps the user experience more practical during interviews and demos.

## API Endpoints

### `POST /upload_pdfs/`

Purpose:

- Upload PDFs and ingest them into Pinecone.

Input:

- Multipart file uploads.

Output:

- Success message if the vector store is updated.

### `POST /ask/`

Purpose:

- Ask a question over the uploaded PDF corpus.

Input:

- Form field: `question`

Output:

- JSON response containing the generated answer and source metadata.

## Data and Model Choices

### Why RAG is used

RAG is ideal here because the assistant needs to answer from a custom set of PDFs. Instead of relying only on a base LLM, the app retrieves relevant document chunks first and then asks the model to answer using that context.

### Why Pinecone is used

Pinecone provides fast vector search, managed indexing, and scalable retrieval for semantically similar chunks.

### Why Google embeddings are used

The project uses Google Generative AI embeddings to convert both document chunks and user questions into the same vector space.

### Why Groq is used

Groq provides low-latency hosted Llama 3 inference, which keeps response generation fast.

## Environment Variables

The backend expects these values in `server/.env`:

```env
GOOGLE_API_KEY=...
GROQ_API_KEY=...
PINECONE_API_KEY=...
PINECONE_INDEX_NAME=medicalindex
```

## Important Runtime Notes

- The backend root route redirects to `/docs`.
- The Pinecone index is created automatically if it does not exist.
- The embedding dimension must match the Pinecone index dimension.
- The same embedding model should be used for both document ingestion and query embedding.
- The Groq key must be valid or `/ask/` will fail with a 401 authentication error.

## Common Interview Questions and Answers

### 1. What problem does this application solve?

It allows users to upload medical PDFs and ask questions over that content using a RAG pipeline, so answers are grounded in the uploaded documents instead of being purely generated from model memory.

### 2. What is RAG and why is it used here?

RAG stands for Retrieval-Augmented Generation. It is used here because the assistant needs to answer from a custom document set, and retrieval improves factual accuracy by injecting relevant context into the prompt.

### 3. Why did you choose Pinecone?

Pinecone is a scalable vector database optimized for semantic search. It works well for storing chunk embeddings and retrieving the most relevant chunks quickly.

### 4. Why do you split PDFs into chunks?

Chunking helps the system retrieve smaller, more focused pieces of text. It improves retrieval precision and prevents large documents from exceeding model or context limits.

### 5. Why use overlapping chunks?

Overlap preserves context across chunk boundaries. Important sentences that span chunk edges are less likely to be lost during retrieval.

### 6. Why must the query and document embeddings use the same model?

Because vector similarity only works correctly when both sides are projected into the same embedding space. If the models differ, the similarity scores are not meaningful.

### 7. Why is the embedding dimension set to 768?

The Pinecone index is configured for 768 dimensions, so the embedding output must match that size. This also keeps storage and retrieval efficient.

### 8. Why did you use `gemini-embedding-2-preview`?

It is the LangChain-supported Gemini embedding model used in the current codebase, and it supports configurable output dimensions for this RAG setup.

### 9. What does the `/ask/` endpoint do internally?

It embeds the user question, searches Pinecone for similar chunks, creates a retriever, runs a RetrievalQA chain with Groq, and returns the answer.

### 10. Why is Groq used for generation instead of retrieval?

Groq is used for the language model layer because it generates the final natural-language answer. Retrieval is handled separately by Pinecone and embeddings.

### 11. What is the role of the prompt template?

The prompt template constrains the model to answer only from the retrieved context and avoid hallucinations, which is especially important in a medical domain.

### 12. How does the app prevent hallucinations?

It uses retrieval from the uploaded documents and instructs the model to answer only from the provided context. If context is insufficient, the prompt tells the model to say it could not find relevant information.

### 13. What happens if the API keys are missing or invalid?

Embedding or generation fails. Invalid Google or Groq keys cause runtime errors, and the question-answer flow will return a 500 response.

### 14. What are the main failure points in this architecture?

The main failure points are invalid API keys, embedding model/version mismatches, Pinecone index misconfiguration, PDF parsing issues, and upstream LLM authentication or rate limits.

### 15. How would you improve this project in production?

I would add async ingestion, better error handling, persistent chat history, user authentication, re-ranking, source citations in the UI, background jobs for large PDFs, and a test suite for the ingestion and retrieval pipeline.

### 16. How would you explain the system to a non-technical interviewer?

Users upload PDFs, the app breaks the PDFs into searchable pieces, stores them in a vector database, and when a question is asked it finds the most relevant pieces and asks the LLM to answer using that evidence.

### 17. Why did you choose Streamlit for the frontend?

Streamlit is quick to build, simple to maintain, and ideal for a compact demo or interview project where the focus is on the AI workflow rather than frontend complexity.

### 18. Why did you use FastAPI for the backend?

FastAPI is lightweight, fast, and makes it easy to define clean API routes for upload and question-answering workflows.

### 19. What is the purpose of source documents in the response?

Source documents help trace the answer back to the retrieved chunks, which improves trust and debuggability.

### 20. If asked about scalability, what would you say?

The current design scales reasonably well for document retrieval because Pinecone handles vector search. To scale further, I would make ingestion asynchronous, store metadata more carefully, and add caching and background workers.

## Short Interview Pitch

This project is a medical RAG chatbot built with Streamlit, FastAPI, Pinecone, Google embeddings, and Groq. Users upload PDFs, the backend chunks and embeds them, stores the vectors in Pinecone, and answers questions by retrieving relevant chunks and passing them to a Groq-hosted Llama 3 model. The design focuses on factual grounding, traceability, and a simple user experience.
