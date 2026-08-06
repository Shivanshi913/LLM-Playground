# LLM Playground

A production-style AI backend built with **FastAPI** and the **OpenAI Python SDK**. This project demonstrates how to integrate Large Language Models (LLMs) into a modular Python application using clean architecture, prompt templates, environment variables, and reusable service layers.

The project is designed as a learning and reference implementation for AI Engineering, covering the fundamentals of backend development, prompt engineering, and LLM API integration.

---

# Features

* FastAPI-based REST API
* OpenAI LLM Integration
* Modular Project Structure
* Prompt Templates
* Environment Variable Configuration
* Pydantic Request Validation
* Automatic Swagger Documentation
* Error Handling
* Production-Oriented Folder Structure

---

# Tech Stack

* Python 3.11+
* FastAPI
* OpenAI Python SDK
* Pydantic
* python-dotenv
* Uvicorn

---

# Project Structure

```text
llm-playground/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── config.py
│
├── routes/
│   ├── __init__.py
│   └── ai_routes.py
│
├── services/
│   ├── __init__.py
│   └── llm_service.py
│
├── schemas/
│   ├── __init__.py
│   └── ai_schema.py
│
├── utils/
│   ├── __init__.py
│   └── prompt_loader.py
│
├── prompts/
│   ├── system.txt
│   ├── summarize.txt
│   ├── translate.txt
│   └── rewrite.txt
│
├── .env
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
└── pyproject.toml
```

---

# Folder Responsibilities

| Folder      | Purpose                                   |
| ----------- | ----------------------------------------- |
| `app/`      | Application entry point and configuration |
| `routes/`   | API endpoints                             |
| `services/` | Business logic and LLM communication      |
| `schemas/`  | Request validation using Pydantic         |
| `utils/`    | Helper utilities                          |
| `prompts/`  | Prompt templates used by the LLM          |

---

# Installation

## Clone the Repository

```bash
git clone <repository-url>

cd llm-playground
```

---

## Create a Virtual Environment

Using `uv`

```bash
uv venv
```

Activate the environment.

Linux/macOS

```bash
source .venv/bin/activate
```

Windows

```powershell
.venv\Scripts\activate
```

---

## Install Dependencies

Using `uv`

```bash
uv sync
```

or

```bash
uv add fastapi "fastapi[standard]" openai python-dotenv
```

Using `pip`

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the project root.

Example:

```env
OPENAI_API_KEY=your_openai_api_key
MODEL_NAME=gpt-5
```

Never commit your `.env` file to version control.

---

# Running the Application

Using FastAPI CLI

```bash
uv run fastapi dev app/main.py
```

or

```bash
fastapi dev app/main.py
```

Using Uvicorn

```bash
uv run uvicorn app.main:app --reload
```

or

```bash
uvicorn app.main:app --reload
```

---

# Interactive API Documentation

Swagger UI

```text
http://127.0.0.1:8000/docs
```

ReDoc

```text
http://127.0.0.1:8000/redoc
```

---

# API Endpoints

## Chat

**POST**

```text
/chat
```

Request

```json
{
    "message": "Explain FastAPI."
}
```

Response

```json
{
    "response": "FastAPI is a modern Python web framework..."
}
```

---

## Summarize

**POST**

```text
/summarize
```

Request

```json
{
    "text": "Long article..."
}
```

Response

```json
{
    "summary": "..."
}
```

---

## Translate

**POST**

```text
/translate
```

Request

```json
{
    "text": "Hello World",
    "language": "French"
}
```

Response

```json
{
    "translation": "Bonjour le monde"
}
```

---

## Rewrite

**POST**

```text
/rewrite
```

Request

```json
{
    "text": "Rewrite this professionally."
}
```

Response

```json
{
    "rewritten": "..."
}
```

---

## Models

**GET**

```text
/models
```

Response

```json
{
    "default_model": "gpt-5"
}
```

---

# Request Lifecycle

```text
User
│
▼
FastAPI Route
│
▼
Pydantic Validation
│
▼
Prompt Loader
│
▼
Prompt Template
│
▼
LLM Service
│
▼
OpenAI API
│
▼
LLM
│
▼
Generated Response
│
▼
JSON Response
│
▼
Client
```

---

# Architecture

```text
                Client
                   │
                   ▼
              FastAPI API
                   │
         ┌─────────┴─────────┐
         ▼                   ▼
     Routes             Configuration
         │
         ▼
   Prompt Loader
         │
         ▼
 Prompt Templates
         │
         ▼
    LLM Service
         │
         ▼
 OpenAI Python SDK
         │
         ▼
      GPT Model
         │
         ▼
   Generated Output
```

---

# Prompt Templates

The application stores prompts as reusable template files.

Current templates include:

* `system.txt`
* `summarize.txt`
* `translate.txt`
* `rewrite.txt`

Keeping prompts outside Python code makes them easier to update, reuse, and maintain.

---

# Error Handling

The project validates incoming requests using Pydantic and includes error handling for common failures such as:

* Missing API Key
* Invalid Request Data
* API Errors
* Network Issues
* Invalid Model Configuration

---

# Future Improvements

* Streaming Responses
* Conversation History
* Prompt Versioning
* Multiple LLM Providers
* Authentication (JWT)
* PostgreSQL Integration
* Redis Caching
* Docker Support
* Unit Tests
* GitHub Actions CI/CD
* Request Logging
* Metrics & Monitoring

---

# Learning Objectives

This project demonstrates:

* FastAPI Fundamentals
* REST API Development
* LLM API Integration
* Prompt Engineering
* Environment Variable Management
* Clean Project Architecture
* Modular Backend Design
* Production-Oriented Development Practices

---

# License

This project is intended for educational and learning purposes. You may modify and extend it for your own projects.
