# Sharp Support System

An AI-powered customer support platform for Sharp products, built with a LangGraph multi-agent backend, Supabase persistence, and a React + Vite chat frontend.

## What This Project Does

- Classifies customer intent from free-text support questions.
- Routes each request through specialized agents (warranty, inventory, scheduling, escalation, technology).
- Uses RAG over product PDFs for product registry, policy, technology, and catalog knowledge.
- Persists chat sessions and conversation history in Supabase.
- Exposes a FastAPI backend and a modern React chat UI.

## Architecture

- Backend API: FastAPI (`main.py`, `api/`)
- Orchestration: LangGraph state machine (`graph/`)
- Agents: Task-specific handlers (`agents/`)
- Knowledge layer: Embeddings + FAISS retrievers (`rag/`, `vectorstores/`, `data/pdfs/`)
- Persistence: Supabase services (`services/`)
- Frontend: React + TypeScript + Vite (`frontend/`)

### Request Flow

```mermaid
flowchart LR
    A[User Message] --> B[/POST /chat/]
    B --> C[Intent Agent]
    C --> D[Entity Extractor]
    D --> E[Supervisor]
    E -->|warranty_claim| F[Product Agent]
    F --> G[Warranty Agent]
    E -->|spare_part_inquiry| H[Inventory Agent]
    E -->|installation_request| I[Scheduling Agent]
    E -->|technical_issue| J[Escalation Agent]
    E -->|general_information| K[Technology Agent]
    G --> L[Response Agent]
    H --> L
    I --> L
    J --> L
    K --> L
    L --> M[Save Conversation]
    M --> N[Chat Response]
```

## Repository Structure

```text
.
|-- main.py
|-- requirements.txt
|-- agents/
|-- api/
|-- graph/
|-- rag/
|-- services/
|-- tests/
|-- tools/
|-- utils/
|-- data/pdfs/
|-- vectorstores/
`-- frontend/
```

## Prerequisites

- Python 3.10+
- Node.js 18+ and npm
- Supabase project (URL + service key)
- Azure OpenAI deployment(s) for chat + embeddings

## Backend Setup

1. Create and activate a virtual environment.
2. Install Python dependencies.
3. Create a `.env` in the repository root.
4. (Optional) Rebuild vector stores from PDFs.
5. Start FastAPI.

### Windows (PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### macOS/Linux

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend URL: `http://localhost:8000`

Swagger docs: `http://localhost:8000/docs`

## Frontend Setup

From the `frontend` directory:

```bash
npm install
npm run dev
```

Default Vite URL: `http://localhost:5173`

Create `frontend/.env` with:

```env
VITE_API_BASE_URL=http://localhost:8000
```

## Quickstart Smoke Test

Use two terminals.

Terminal 1 (backend):

```powershell
cd D:\sharp-support-system
.\venv\Scripts\Activate.ps1
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Terminal 2 (frontend):

```powershell
cd D:\sharp-support-system\frontend
npm run dev
```

Smoke-test the API in a third terminal (or browser):

```powershell
# 1) Health
Invoke-RestMethod http://localhost:8000/health

# 2) Create a chat session
$newChat = Invoke-RestMethod -Method Post http://localhost:8000/new-chat
$newChat

# 3) Send a message
$body = @{
    session_id = $newChat.session_id
    message    = "Tell me about Sharp inverter AC technology"
} | ConvertTo-Json

Invoke-RestMethod -Method Post http://localhost:8000/chat -ContentType "application/json" -Body $body

# 4) Verify history was saved
Invoke-RestMethod http://localhost:8000/history/$($newChat.session_id)
```

Expected results:

- `/health` returns `{"status":"ok"}`
- `/new-chat` returns a `session_id`
- `/chat` returns a non-empty `response`
- `/history/{session_id}` includes both user and assistant messages

## Environment Variables

Create a `.env` file in the project root with at least:

```env
# Azure OpenAI
AZURE_OPENAI_API_KEY=your_key
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
OPENAI_API_VERSION=2024-02-15-preview
AZURE_CHAT_DEPLOYMENT=your_chat_deployment_name
AZURE_EMBEDDING_DEPLOYMENT=your_embedding_deployment_name

# Supabase
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your_service_role_or_api_key

# Optional table overrides
SUPABASE_TABLE_CONVERSATIONS=conversations
SUPABASE_TABLE_CHAT_SESSIONS=chat_sessions
SUPABASE_TABLE_TECHNICIANS=technicians
SUPABASE_TABLE_TICKETS=tickets
SUPABASE_TABLE_INVENTORY=inventory
SUPABASE_TABLE_APPOINTMENTS=appointments

# Optional behavior defaults
DEFAULT_CUSTOMER_NAME=Valued Customer
DEFAULT_APPOINTMENT_TIME=Next Available Slot
TICKET_DEFAULT_STATUS=Open
ESCALATION_DEFAULT_PRIORITY=Medium
ESCALATION_HIGH_PRIORITY_KEYWORDS=urgent,immediately,asap,critical,broken,not working,emergency,damage,fire,flood
```

## Supabase Data Expectations

The services expect these tables and core fields:

- `chat_sessions`: `session_id`, `title`, `user_id`, `created_at`, `updated_at`
- `conversations`: `session_id`, `user_query`, `ai_response`, `created_at`
- `technicians`: `city`, `available`, `technician_name` (plus any additional fields)
- `appointments`: `customer_name`, `technician_name`, `city`, `appointment_date`, `appointment_time`, `status`
- `tickets`: `ticket_number`, `customer_name`, `issue`, `priority`, `status`
- `inventory`: `part_name` and stock/location details used by your inventory responses

## Build Vector Stores (Optional/Rebuild)

Run this when PDFs are changed or when initializing vector indexes:

```bash
python -m rag.ingest
```

Source PDFs are expected in `data/pdfs/`, and FAISS indexes are saved under `vectorstores/`.

## API Endpoints

- `GET /health` - health check
- `POST /new-chat` - create a new chat session
- `POST /chat` - send message for agentic response
- `GET /history/{session_id}` - conversation history
- `GET /sessions` - list sessions
- `GET /session/{session_id}` - session details
- `PATCH /session/{session_id}/title` - update title
- `DELETE /session/{session_id}` - delete session

## Running Tests

```bash
pytest -q
```

Or run specific tests:

```bash
pytest tests/test_graph.py -q
```

## Notes

- `vectorstores/` already contains FAISS indexes; you can start without re-ingesting unless source PDFs changed.
- CORS is preconfigured for local frontend ports (`5173` and `4173`).
- The backend depends on valid Azure OpenAI and Supabase credentials at startup/runtime.

## Troubleshooting

### 1) Backend fails on startup with missing env/config errors

Symptoms:

- Errors about missing Azure or Supabase credentials
- `NoneType` or authentication errors during first request

Fix:

- Ensure root `.env` exists and is populated (you can start from `.env.example`).
- Verify these values are not empty: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `OPENAI_API_VERSION`, `AZURE_CHAT_DEPLOYMENT`, `AZURE_EMBEDDING_DEPLOYMENT`, `SUPABASE_URL`, `SUPABASE_KEY`.
- Restart the backend after editing `.env`.

### 2) Supabase authentication or table errors

Symptoms:

- `Invalid API key`, `JWT`/permission errors, or table not found responses

Fix:

- Confirm `SUPABASE_URL` and `SUPABASE_KEY` are correct for your project.
- Check table names match your schema (or override with `SUPABASE_TABLE_*` variables).
- Ensure required tables exist: `chat_sessions`, `conversations`, `technicians`, `appointments`, `tickets`, `inventory`.

### 3) Azure OpenAI deployment mismatch

Symptoms:

- 404/400 responses from Azure OpenAI
- deployment not found/model not available errors

Fix:

- Confirm `AZURE_CHAT_DEPLOYMENT` and `AZURE_EMBEDDING_DEPLOYMENT` exactly match deployment names in Azure.
- Verify `AZURE_OPENAI_ENDPOINT` format: `https://<resource>.openai.azure.com`.
- Verify `OPENAI_API_VERSION` is supported by your Azure resource.

### 4) RAG/vectorstore loading issues

Symptoms:

- Errors loading FAISS indexes
- poor or empty retrieval results

Fix:

- Rebuild indexes with:

```bash
python -m rag.ingest
```

- Ensure source PDFs exist under `data/pdfs/` with expected filenames.
- Ensure backend uses the same embedding deployment that was used to build indexes.

### 5) Frontend cannot reach backend

Symptoms:

- Network/CORS errors in browser console
- chat requests fail immediately

Fix:

- Ensure backend is running on `http://localhost:8000`.
- Ensure `frontend/.env` contains `VITE_API_BASE_URL=http://localhost:8000`.
- Restart Vite after changing `frontend/.env`.
- If using a different frontend origin/port, update backend CORS allowlist in `main.py`.

### 6) Session or history endpoints return 404

Symptoms:

- `/chat` or `/history/{session_id}` returns `Session not found`

Fix:

- Always call `POST /new-chat` first and reuse that `session_id` for subsequent calls.
- Verify the session row is being created in your `chat_sessions` table.

## Tech Stack

- Python, FastAPI, LangGraph, LangChain
- Azure OpenAI (chat + embeddings)
- FAISS for retrieval indexes
- Supabase for persistence
- React, TypeScript, Vite, Tailwind, Framer Motion
