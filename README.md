
# Multi-Domain LLM Agent

An intelligent multi-domain AI assistant powered by local Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and automatic domain routing.

## Features

- Automatic query classification and domain routing.
- Four specialized domains: Healthcare, Finance, Business and Coding.
- Local LLM integration using Ollama and Qwen 2.5 7B.
- Retrieval-Augmented Generation (RAG).
- Real-time streaming responses.
- FastAPI backend.
- React frontend.
- Docker-based development environment.

## Tech Stack

**Frontend:** React, JavaScript, Tailwind CSS

**Backend:** Python, FastAPI

**AI/ML:** Ollama, Qwen 2.5 7B, LangChain, RAG

**Database:** ChromaDB

**Deployment:** Docker

## Architecture

React Frontend → FastAPI Backend → Domain Router → Specialized AI Agent → Ollama LLM

The RAG pipeline retrieves relevant context from the knowledge base before generating responses.

## Supported Domains

| Domain | Purpose |
|---|---|
| Healthcare | Health-related information |
| Finance | Financial concepts and analysis |
| Business | Business strategy and analysis |
| Coding | Programming and technical assistance |

## Run Locally

### Prerequisites

- Python
- Node.js
- Docker Desktop
- Ollama

### Start Ollama

```bash
ollama pull qwen2.5:7b
ollama serve
```

### Start the application

```bash
docker compose up --build
```

Frontend: http://localhost:3000

Backend API: http://localhost:8000

API Documentation: http://localhost:8000/docs

## Current Status

The application supports automatic domain routing, local LLM inference, RAG integration and streaming responses.

Further improvements and deployment are in progress.

## Author

Developed as an AI/ML engineering project.
