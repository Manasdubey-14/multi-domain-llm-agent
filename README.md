# Multi-Domain LLM Agent

An intelligent AI assistant that understands queries across multiple domains, automatically routes them to specialized agents, retrieves relevant knowledge using RAG, and generates responses using a locally hosted Large Language Model.

<p align="center">
  **Built with React · FastAPI · LangChain · ChromaDB · Ollama**
</p>

---

## Overview

The Multi-Domain LLM Agent is an AI-powered application designed to handle questions across four specialized domains:

- Healthcare
- Finance
- Business
- Coding

It uses automatic query classification to identify the appropriate domain and generate relevant responses.

The application runs locally using **Qwen 2.5 7B through Ollama**, reducing dependency on paid LLM APIs.

## Key Features

- **Intelligent Domain Routing:** Automatically classifies user queries into the appropriate domain.
- **Specialized AI Agents:** Separate agent configurations for healthcare, finance, business and coding.
- **Retrieval-Augmented Generation (RAG):** Retrieves relevant information from a domain-specific knowledge base.
- **Real-Time Streaming:** Displays generated responses progressively.
- **Local LLM Inference:** Runs Qwen 2.5 7B using Ollama.
- **FastAPI Backend:** Provides API endpoints for chat, model selection and domain handling.
- **Modern React Interface:** Interactive chat interface with domain selection.
- **Docker Integration:** Containerized frontend and backend development environment.

## Architecture

```mermaid
flowchart TD
    A[React Frontend] --> B[FastAPI Backend]
    B --> C[Query Router]
    C --> D[Healthcare Agent]
    C --> E[Finance Agent]
    C --> F[Business Agent]
    C --> G[Coding Agent]

    D --> H[RAG Retrieval]
    E --> H
    F --> H
    G --> H

    H --> I[ChromaDB Knowledge Base]
    H --> J[Ollama - Qwen 2.5 7B]
    J --> K[Generated Response]
    K --> A
```

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React, JavaScript, Tailwind CSS |
| Backend | Python, FastAPI |
| LLM | Qwen 2.5 7B |
| LLM Runtime | Ollama |
| AI Framework | LangChain |
| Vector Database | ChromaDB |
| Retrieval | RAG |
| Containerization | Docker, Docker Compose |
| Version Control | Git, GitHub |

## Supported Domains

| Domain | Capabilities |
|---|---|
| Healthcare | General health and wellness information |
| Finance | Financial concepts and analysis |
| Business | Business strategy and market analysis |
| Coding | Programming and technical assistance |

## Project Structure

```text
multi-domain-llm-agent/
│
├── backend/
│   ├── agents/
│   │   └── domains/
│   │       ├── base.py
│   │       ├── healthcare.py
│   │       ├── finance.py
│   │       ├── business.py
│   │       └── coding.py
│   │
│   ├── api/
│   ├── config/
│   ├── models/
│   ├── rag/
│   ├── tools/
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── App.js
│   │   └── index.js
│   └── Dockerfile
│
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

Install the following:

- Python 3.10+
- Node.js
- Docker Desktop
- Ollama
- Git

### 1. Clone the repository

```bash
git clone https://github.com/Manasdubey-14/multi-domain-llm-agent.git

cd multi-domain-llm-agent
```

### 2. Download the local model

```bash
ollama pull qwen2.5:7b
```

Ensure Ollama is running before starting the application.

### 3. Configure environment variables

Create the required environment configuration using `.env.example` as a reference.

For Docker Desktop on Windows, the backend must be configured to reach Ollama through:

```env
OLLAMA_BASE_URL=http://host.docker.internal:11434
OLLAMA_MODEL=qwen2.5:7b
```

Do not add API keys unless you configure an external provider.

### 4. Start the application

From the project root:

```bash
docker compose up --build
```

### 5. Access the application

| Service | URL |
|---|---|
| Frontend | http://localhost:3000 |
| Backend | http://localhost:8000 |
| API Documentation | http://localhost:8000/docs |

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Backend health check |
| GET | `/api/models` | Available model configurations |
| GET | `/api/domains` | Supported domains |
| POST | `/api/chat` | Standard chat response |
| POST | `/api/chat/stream` | Streaming chat response |

## Future Improvements

- Semantic LLM-based domain classification.
- Conversation history and persistent memory.
- Improved RAG retrieval and document ingestion.
- Additional local and cloud LLM providers.
- Performance optimization and inference benchmarking.
- User authentication.
- Cloud deployment.

## Current Project Status

The application currently supports local LLM inference, automatic domain routing, domain-specific agents, RAG integration and streaming responses.

Cloud deployment and further enhancements are planned.

## Author

**Manas Dubey**

B.Tech – Artificial Intelligence & Machine Learning

GitHub: https://github.com/Manasdubey-14

---

*Developed as an AI/ML engineering project to explore multi-agent systems, local LLMs, RAG and full-stack AI application development.*
