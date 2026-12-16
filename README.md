# 🧠 DocuNexus AI
### Document Intelligence AI — Your Documents. One Intelligent Workspace.

**DocuNexus AI** is an AI-powered document intelligence platform that transforms static documents into searchable, understandable and interactive knowledge sources using **Retrieval-Augmented Generation (RAG), Google Gemini, FastAPI and React.**

Upload documents, extract information, discover relevant content and ask questions in natural language — all through one intelligent workspace.

---

## 🚀 Overview

Traditional document workflows require users to manually search through lengthy PDFs, research papers, reports and technical documents.

DocuNexus AI aims to simplify this process by combining document processing, semantic retrieval and Large Language Models (LLMs).

The platform allows users to upload supported documents, process their contents and interact with their information through an AI-powered assistant.

**The vision:** Turn documents into knowledge that users can actually interact with.

---

## ✨ Features

### 🔐 Authentication & User Management
- User registration and login.
- Secure password hashing.
- JWT-based authentication.
- Protected API endpoints.
- User-specific document access.

### 📁 Intelligent Document Management
- Upload PDF, DOCX and TXT documents.
- Extract text from supported file formats.
- Maintain a personal document library.
- Retrieve extracted document text.
- Search and delete documents.
- Document ownership validation.

### 🧠 AI-Powered Document Intelligence
- Gemini-powered text embeddings.
- Semantic retrieval of relevant document passages.
- Natural-language question answering.
- Context-aware AI-generated responses.
- Document-based information discovery.

### 🔎 Retrieval-Augmented Generation (RAG)
- Document text extraction.
- Intelligent text chunking.
- Embedding generation.
- Semantic similarity search.
- Context retrieval.
- AI answer generation grounded in retrieved passages.

### 💬 AI Assistant
- Ask questions about uploaded documents.
- Receive context-aware responses.
- Inspect supporting source excerpts.
- Maintain conversation history.

### 🛡️ Security
- Password hashing using Argon2.
- Token-based authentication.
- Protected document operations.
- User-level access validation.
- Environment-based secret configuration.
- Configurable upload-size restrictions.

---

## 🏗️ System Architecture

```text
                   USER
                     |
                     v
               REACT FRONTEND
                     |
                     v
                FASTAPI
                     |
           +---------+---------+
           |                   |
           v                   v
      AUTHENTICATION      DOCUMENT API
           |                   |
           v                   v
        DATABASE        TEXT EXTRACTION
                               |
                               v
                         TEXT CHUNKING
                               |
                               v
                       GEMINI EMBEDDINGS
                               |
                               v
                       SEMANTIC SEARCH
                               |
                               v
                        CONTEXT RETRIEVAL
                               |
                               v
                           GEMINI LLM
                               |
                               v
                         AI RESPONSE
                               |
                               v
                             USER
```

### How the RAG Pipeline Works

| Step | Process | Description |
|---|---|---|
| 01 | Upload | User uploads a document. |
| 02 | Extraction | Backend extracts readable text. |
| 03 | Chunking | Text is divided into smaller sections. |
| 04 | Embeddings | Text is converted into vector representations. |
| 05 | Retrieval | Relevant passages are identified using semantic similarity. |
| 06 | Generation | Gemini generates an answer using retrieved context. |
| 07 | Response | User receives an AI-generated answer with source information. |

---

## 🛠️ Technology Stack

| Category | Technology |
|---|---|
| Frontend | React, TypeScript |
| Backend | Python, FastAPI |
| Database | SQLite, SQLAlchemy |
| AI Model | Google Gemini |
| AI Architecture | Retrieval-Augmented Generation |
| NLP | Text Processing, Embeddings |
| PDF Processing | PyMuPDF |
| Authentication | JWT, Argon2 |
| API Documentation | Swagger UI, OpenAPI |
| Testing | Pytest, HTTPX |
| Version Control | Git, GitHub |
| CI/CD | GitHub Actions |

---

## 📂 Project Structure

```text
docunexus-ai/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── database/
│   │
│   ├── tests/
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   └── src/
│       ├── components/
│       ├── pages/
│       ├── Library.tsx
│       ├── api.ts
│       └── main.tsx
│
├── .github/
│   └── workflows/
│
├── .env.example
├── .gitignore
└── README.md
```

*Note: This is a representative structure; some directories may contain additional files.*

---

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.11 or later.
- Node.js and npm.
- Git.
- Google Gemini API key for AI functionality.

### 1. Clone the Repository

```bash
git clone https://github.com/ahmedmaazmohammed21/docunexus-ai.git

cd docunexus-ai
```

### 2. Configure the Backend

```bash
cd backend

python -m venv venv
```

Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a reference.

```env
SECRET_KEY=your_secure_random_secret_key
GEMINI_API_KEY=your_google_gemini_api_key
```

Generate a strong random secret key. Never commit your `.env` file or API credentials.

Get your Gemini API key:

https://aistudio.google.com/apikey

### 4. Start the Backend

From the backend directory:

```bash
python -m uvicorn main:app --reload
```

Backend:

http://127.0.0.1:8000

Interactive API documentation:

http://127.0.0.1:8000/docs

### 5. Start the Frontend

Open another terminal:

```bash
cd frontend

npm install

npm run dev
```

Open the frontend URL displayed in your terminal.

---

## 🔌 API Endpoints

The FastAPI backend exposes RESTful endpoints.

### Authentication

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/auth/register` | Register a user |
| POST | `/api/auth/login` | User authentication |
| GET | `/api/auth/me` | Get current user |
| POST | `/api/auth/logout` | Logout |

### Documents

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/documents` | List documents |
| POST | `/api/documents` | Upload document |
| GET | `/api/documents/{doc_id}/text` | Retrieve extracted text |
| DELETE | `/api/documents/{doc_id}` | Delete document |

### Health Check

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Check API health |

For the complete API specification, visit `/docs` after starting the backend.

---

## 🧠 Core Concepts

### Retrieval-Augmented Generation (RAG)

RAG combines information retrieval with language generation. Instead of relying only on a model's training knowledge, the system retrieves relevant information from an external knowledge source and provides it to the model as context.

In DocuNexus AI, uploaded documents provide that knowledge source.

### Embeddings

Embeddings are numerical representations of text that capture semantic meaning. They help identify conceptually related passages, even when the wording differs.

### Large Language Models (LLMs)

LLMs are AI models capable of understanding and generating human language. Google Gemini powers the AI question-answering workflow in this project.

---

## 🔒 Security Considerations

The project includes foundational security practices:

- Password hashing.
- JWT-based authentication.
- Protected API endpoints.
- Document ownership validation.
- Environment-based secret management.
- Configurable file upload limits.

Additional production hardening is still necessary, including advanced file validation, malware scanning, rate limiting, prompt-injection protection, secure deployment and robust file lifecycle management.

Do not upload confidential documents to an untrusted deployment.

---

## 🧪 Testing

Run backend tests:

```bash
cd backend

python -m pytest -q
```

Build the frontend:

```bash
cd frontend

npm install

npm run build
```

GitHub Actions is included for automated checks. Review the workflow results before treating a release as verified.

---

## 🗺️ Future Roadmap

- [ ] OCR support for scanned documents.
- [ ] Dedicated vector database integration.
- [ ] Background document processing.
- [ ] Advanced metadata filtering.
- [ ] Improved page-level citations.
- [ ] Multi-document question answering.
- [ ] AI-powered document summarization.
- [ ] Export summaries and reports.
- [ ] Advanced prompt-injection protection.
- [ ] Production deployment.
- [ ] Performance and scalability improvements.

---

## 🎯 Project Objective

DocuNexus AI explores the practical application of modern AI technologies in document intelligence.

It brings together:

- Full-stack web development.
- Backend engineering.
- REST API development.
- Database management.
- Document processing.
- Natural Language Processing (NLP).
- Large Language Models (LLMs).
- Vector embeddings.
- Retrieval-Augmented Generation.
- Application security.

The objective is to build an intelligent software platform that makes information retrieval and document understanding easier.

---

## 👨‍💻 Author

**Mohd Maaz Ahmed**

B.Tech — Computer Science and Engineering

- GitHub: [@ahmedmaazmohammed21](https://github.com/ahmedmaazmohammed21)
- LinkedIn: [Mohd Maaz Ahmed](https://www.linkedin.com/in/maaz-ahmed-680122364/)

---

## 📜 License

This project is intended to be released under the MIT License. See the `LICENSE` file once added.

---

⭐ If you find this project interesting, consider giving the repository a star!

**DocuNexus AI — Turning documents into knowledge.**
