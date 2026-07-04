# 🏥 Medical ChatBot — RAG-based AI Assistant

![Medical Assistant Thumbnail](./assets/medicalAssistant.png)

> **Built by [Abhinay Palle](https://github.com/abhinay-25)**
> 📧 palleabhinay462@gmail.com

---

## 🧠 Project Overview

**Medical ChatBot** is an intelligent **AI-powered medical assistant** built using **Retrieval-Augmented Generation (RAG)**. It allows users to upload their own medical documents (e.g., textbooks, lab reports, clinical notes), and the system answers queries by retrieving the most relevant content before generating a precise, context-aware response — reducing hallucinations dramatically compared to vanilla LLMs.

This project was designed and developed entirely by **Abhinay Palle** as part of an exploration into applied AI and NLP in the healthcare domain.

---

## 🎓 What is RAG?

**RAG (Retrieval-Augmented Generation)** enhances language models by supplying relevant external context retrieved from a knowledge base. Instead of relying solely on the model's training data, RAG fetches the most semantically relevant chunks from uploaded documents and feeds them as context before generating the answer — making it highly accurate for specialized domains like **medicine**.

---

## 🔄 System Architecture

```
User Query
   ↓
Query Embedding (Google Generative AI)
   ↓
Pinecone Vector DB  ←  Embedded Chunks  ←  Semantic Chunking  ←  PDF Loader
   ↓
Retrieved Relevant Docs
   ↓
RAG Chain (Groq LLaMA3-70B + LangChain)
   ↓
LLM-generated Answer  →  Streamlit UI
```

For a detailed architecture view, see **[MedicalAssistant.pdf](./assets/MedicalAssistant.pdf)**

---

## ✨ Features

- 📄 Upload one or more medical PDFs (notes, books, research papers)
- 🔍 Auto-extracts text and splits into semantic chunks
- 🧬 Embeds chunks using **Google Generative AI** embeddings
- 🗄️ Stores and retrieves vectors via **Pinecone Vector DB**
- 🤖 Generates accurate answers using **Groq's LLaMA3-70B** model
- ⚡ FastAPI backend with clean REST endpoints
- 🖥️ Streamlit-based interactive chat UI with download history support
- 🌐 Deployable on **Render**

---

## 🌐 Tech Stack

| Component    | Technology                      |
|--------------|---------------------------------|
| LLM          | Groq API (LLaMA3-70B)           |
| Embeddings   | Google Generative AI / BGE      |
| Vector DB    | Pinecone                        |
| Framework    | LangChain                       |
| Backend      | FastAPI (Python)                |
| Frontend     | Streamlit                       |
| Deployment   | Render                          |
| Package Mgr  | uv                              |

---

## 📡 API Endpoints

```http
POST /upload_pdfs/    →  Upload one or more PDF files
POST /ask/            →  Ask a question (form field: `question`)
```

---

## 📁 Project Structure

```
Medical_ChatBot/
├── assets/
│   ├── DIABETES.pdf
│   ├── MedicalAssistant.pdf
│   └── medicalAssistant.png
├── client/
│   ├── components/
│   │   ├── chatUI.py
│   │   ├── history_download.py
│   │   └── upload.py
│   ├── utils/
│   │   └── api.py
│   ├── app.py
│   ├── config.py
│   └── requirements.txt
├── server/
│   ├── middlewares/
│   │   └── exception_handlers.py
│   ├── modules/
│   │   ├── llm.py
│   │   ├── load_vectorstore.py
│   │   ├── pdf_handlers.py
│   │   └── query_handlers.py
│   ├── routes/
│   │   ├── ask_question.py
│   │   └── upload_pdfs.py
│   ├── logger.py
│   ├── main.py
│   └── requirements.txt
├── main.py
├── smoke_test.py
└── README.md
```

---

## ⚡ Quick Setup

### 🔧 Backend (Server)

```bash
# Clone the repository
git clone https://github.com/abhinay-25/Medical_ChatBot.git
cd Medical_ChatBot/server

# Create virtual environment
uv venv
# Activate (Windows)
.venv\Scripts\activate

# Install dependencies
uv pip install -r requirements.txt

# Configure environment variables — create a .env file
GOOGLE_API_KEY=your_google_api_key
GROQ_API_KEY=your_groq_api_key
PINECONE_API_KEY=your_pinecone_api_key

# Start the server
uvicorn main:app --reload --port 8000
```

### 🖥️ Frontend (Client)

```bash
cd Medical_ChatBot/client

# Create virtual environment
uv venv
.venv\Scripts\activate

# Install dependencies
uv pip install -r requirements.txt

# Launch the Streamlit app
streamlit run app.py
```

---

## 🌐 Deployment

Deployed on [Render](https://render.com). Start command:

```bash
uvicorn main:app --host 0.0.0.0 --port 10000
```

---

## 👨‍💻 About the Developer

| | |
|---|---|
| **Name** | Abhinay Palle |
| **GitHub** | [@abhinay-25](https://github.com/abhinay-25) |
| **Email** | palleabhinay462@gmail.com |

This project is part of my journey into **AI/ML**, **NLP**, and **applied healthcare technology**. Feel free to reach out for collaborations or queries!

---

## 🎉 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

⭐ *If you found this helpful, please give the repo a star!*
