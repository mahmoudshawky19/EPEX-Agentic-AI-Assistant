# EPEX Agentic AI Assistant

An AI-powered knowledge and research assistant for the EPEX platform.

The project combines an ASP.NET Core backend with a Python-based agent service to provide context-aware conversations, RAG-based retrieval from an EPEX knowledge base, and web search for current information.

## Architecture

```text
                        Client
                          |
                          v
                +-------------------+
                | ASP.NET Core API  |
                |       :5000       |
                +---------+---------+
                          |
                  ASP.NET Core Identity
                          |
                     SQL Server
                          |
                  Conversation Data
                          |
                          v
                +-------------------+
                | Python Agent      |
                |       :8000       |
                +---------+---------+
                          |
                    LangGraph Agent
                          |
              +-----------+-----------+
              |                       |
              v                       v
        +-----------+           +-----------+
        |  Qdrant   |           |  Tavily   |
        |    RAG    |           | Web Search|
        +-----------+           +-----------+
              \                       /
               \                     /
                +--------+----------+
                         |
                         v
                       Groq
```

## Features

* Agentic workflow built with LangGraph
* RAG pipeline using Qdrant
* Local embeddings using `sentence-transformers/all-MiniLM-L6-v2`
* EPEX knowledge base for platform and tool information
* Web search using Tavily
* Groq LLM integration
* Conversation history
* Persistent conversations and messages
* ASP.NET Core Identity authentication
* JWT bearer authentication
* Entity Framework Core
* SQL Server
* Clean Architecture-style project separation
* Python AI service integrated with ASP.NET Core through HTTP

## Project Structure

```text
EPEX-Agentic-AI-Assistant/
│
├── EpexChatbot.Api/
│   ├── Controllers/
│   └── Program.cs
│
├── Application/
│   ├── DTOs/
│   └── Interfaces/
│
├── Domain/
│   ├── Entities/
│   └── Enums/
│
├── Infrastructure/
│   ├── AI/
│   ├── Identity/
│   ├── Persistence/
│   └── Migrations/
│
├── app/
│   ├── agents/
│   ├── knowledge/
│   ├── services/
│   ├── tools/
│   └── main.py
│
├── .env.example
├── .gitignore
├── EpexChatbot.slnx
└── requirements.txt
```

## How It Works

### 1. EPEX Knowledge Retrieval

Questions related to EPEX tools and platform capabilities are handled through the internal knowledge base.

```text
User Question
      |
      v
Embedding Model
      |
      v
Qdrant
      |
      v
Relevant EPEX Knowledge
      |
      v
Groq LLM
      |
      v
Final Answer
```

The knowledge base currently contains information about EPEX tools across platforms such as:

* Facebook
* Instagram
* X
* Telegram
* WhatsApp
* LinkedIn
* Google Maps
* Websites

### 2. Web Research

For current or time-sensitive questions, the agent can use Tavily.

```text
User Question
      |
      v
LangGraph Agent
      |
      v
Web Search Tool
      |
      v
Tavily
      |
      v
Search Results
      |
      v
Groq
      |
      v
Final Answer
```

### 3. Conversation History

Conversation messages are persisted in SQL Server.

```text
User
 |
 +-- Conversation
       |
       +-- User Message
       +-- Assistant Message
       +-- User Message
       +-- Assistant Message
```

The ASP.NET Core backend retrieves previous messages and sends the conversation history to the Python agent so the model can maintain conversational context.

## Technologies

### Backend

* C#
* ASP.NET Core 10
* ASP.NET Core Identity
* Entity Framework Core 10
* SQL Server

### AI Service

* Python
* FastAPI
* LangChain
* LangGraph
* Groq
* Qdrant
* Tavily
* Hugging Face Sentence Transformers
* LangSmith

## Configuration

Create a `.env` file based on `.env.example`.

Example:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=your_groq_model

TAVILY_API_KEY=your_tavily_api_key

LANGSMITH_TRACING=true
LANGSMITH_ENDPOINT=https://api.smith.langchain.com
LANGSMITH_API_KEY=your_langsmith_api_key
LANGSMITH_PROJECT=agentic-chatbot-project

QDRANT_URL=http://localhost:6333
QDRANT_COLLECTION=knowledge_base

AGENT_SERVICE_PORT=8000
AGENT_SERVICE_HOST=0.0.0.0
MAX_ITERATIONS=10
TEMPERATURE=0.7

ASP_NET_API_URL=http://localhost:5000
ASP_NET_API_KEY=your_asp_net_api_key
```

Never commit the real `.env` file or API keys.

## Running the Project

### 1. Start Qdrant

Qdrant is running locally on port `6333`.

```powershell
cd D:\Tools\qdrant
.\qdrant.exe
```

### 2. Activate the Python environment

```powershell
cd "D:\Skills\AI Agents\chatbot - p1"
.venv\Scripts\activate
```

### 3. Index the EPEX knowledge base

```powershell
python -m app.knowledge.ingest
```

### 4. Start the Python Agent

```powershell
uvicorn app.main:app --reload --port 8000
```

Python API:

```text
http://localhost:8000/docs
```

### 5. Start ASP.NET Core

```powershell
dotnet run --project .\EpexChatbot.Api --urls "http://localhost:5000"
```

OpenAPI:

```text
http://localhost:5000/openapi/v1.json
```

## Authentication Flow

The backend uses ASP.NET Core Identity.

Typical flow:

```text
POST /register
      |
      v
POST /login?useCookies=false
      |
      v
Access Token
      |
      v
Authorization: Bearer <token>
      |
      v
POST /api/Chat
```

## Example

Request:

```json
{
  "conversationId": 1,
  "message": "Which tool can extract Instagram followers?"
}
```

Response:

```json
{
  "conversationId": 1,
  "response": "The EPEX tool that extracts Instagram followers is ExtractInstagramFollowers."
}
```

## Design Goals

The project was designed to keep the application responsibilities separated:

```text
Domain
  ↓
Application
  ↓
Infrastructure
  ↓
API
```

The ASP.NET Core application is responsible for authentication, persistence, conversations, and API orchestration, while the Python service is responsible for the AI agent workflow and retrieval tools.

## Current Scope

This project is focused on:

* EPEX knowledge assistance
* Retrieval-augmented generation
* Conversational context
* Current web research

The EPEX tools referenced by the knowledge base are informational only. The agent does not execute those platform automation tools.

## Future Improvements

* Better retrieval filtering using tool and platform metadata
* Streaming AI responses
* Conversation management endpoints
* Improved evaluation and testing for RAG quality
* Better observability and LangSmith tracing
* Production deployment and containerization
