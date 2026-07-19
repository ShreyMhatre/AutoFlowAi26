# AutoFlowAi

The project combines:

- Agent-based reasoning
- Retrieval-Augmented Generation (RAG)
- Tool calling through MCP
- Intelligent Context Preloading
- Workflow scheduling
- LLM-agnostic execution (local and cloud)
- Desktop-first user experience

---

## Key Features

### Natural Language Automation

Convert instructions like 

> "Send the latest project report to John tomorrow at 9 AM."

into executable workflows without writing code.

---

### Core Architecture Innovations

- **Intelligent Context Preloading & Fetch/Fallback**: Guarantees the execution of scheduled tasks that depend on local user files. At schedule time, the agent preloads a snapshot of the required file. At execution time, it fetches a fresh version if the client is online, or falls back to the preloaded snapshot if offline, prioritizing data freshness while guaranteeing execution.
- **Delegated RAG**: A privacy-preserving pattern used for reasoning about sensitive local data. The server delegates the RAG query to the client-side agent, which performs embedding and retrieval locally. Only the most relevant, small snippets of text are returned to the server, minimizing data exposure.
- **Dynamic Tool Selection ("RAG for Tools")**: Optimizes the agent's context window by treating the Tool Registry as a retrievable database. The agent performs a quick reasoning step to select only the most relevant tools for a task, keeping its working context lean and focused.

---

### LLM-Agnostic Architecture

AutoFlow AI is not limited to any single language model. Its open architecture allows users to connect any LLM based on their preferences.

- Connect any preferred cloud API or local inference engine.
- Supports local execution via platforms like Ollama.
- Automatic fallback to local inference if cloud model connections are unavailable.

---

### MCP Tool Integration

Supports runtime integration of external tools using the **Model Context Protocol (MCP)**. External resources are accessed securely via dedicated Client Side and Server Side MCP Servers.

Examples include:

- Email
- Calculator
- Local filesystem
- Custom STDIO servers
- SSE servers

---

### Desktop Application & Client-Side Tools

Electron-based desktop interface including:

- Chat interface
- Knowledge panel
- Scheduled tasks
- Dashboard
- Client Side Tools (MCP Server): Exposes tools for filesystem access and runs the Delegated RAG pipeline locally.

---

## Architecture

The system utilizes a containerized blueprint, deploying a central brain with local workers.

```text
  Client Environment                          Server Environment (Docker Containers)
  
┌────────────────────┐                     ┌───────────────────────────────────────┐
│                    │                     │ 1. Server Gateway                     │
│  React/Next.js     │                     │    - Auth middleware & Routing        │
│  Frontend Client   │ ──────── HTTP ─────▶│                                       │
│                    │                     └─────────────────┬─────────────────────┘
└─────────┬──────────┘                                       │
          │                                                  ▼
          │                                ┌───────────────────────────────────────┐
          │                                │ 2. RAG Agent Main Service             │
          │                                │    - FastAPI                          │
          │                                │    - LangGraph Workflow               │
          │                                │    - Flexible LLM Integration         │
          │                                └────────┬───────────────────┬──────────┘
          │                                         │                   │
          │                                         ▼                   ▼
┌─────────▼──────────┐                     ┌────────────────┐   ┌──────────────────┐
│                    │                     │ 3. ChromaDB    │   │ 4. PostgreSQL    │
│  Client MCP Server │ ◀─── WebSocket ───▶ │    - Vector    │   │    - User DB     │
│  (Delegated RAG)   │                     │      Store     │   │                  │
│                    │                     └────────────────┘   └──────────────────┘
└────────────────────┘                                                  ▲
                                                                        │
                                           ┌────────────────────────────┴──────────┐
                                           │ 5. Scheduler Layer                    │
                                           │    - Celery/Cron jobs                 │
                                           │    - Background tasks                 │
                                           └───────────────────────────────────────┘
                                                                        
                                           ┌───────────────────────────────────────┐
                                           │ 6. MCP Registry (Optional)            │
                                           │    - Tool definitions                 │
                                           └───────────────────────────────────────┘
```

---

## Tech Stack

### Frontend & Client

- Electron
- React / Next.js
- TypeScript
- Client-side MCP Server (FastAPI)

### Backend (Main Service & Gateway)

- FastAPI
- Traefik / Gateway Service
- Python
- LangGraph & LangChain
- Session Management: JWT and passlib

### Observability

- LangSmith: Captures detailed traces of agent runs, monitors performance, and provides debugging.

### AI & Vector Database

- LLM-Agnostic (Open to any cloud or local LLM via LangChain)
- ChromaDB

### Database & Caching

- PostgreSQL: Persists user data and scheduled task queues.
- Redis / RabbitMQ: Serves as a message broker and manages the Client Session Registry.

### Scheduling Layer

- Celery: Manages the lifecycle of asynchronous, scheduled tasks via separate worker processes.

---

## Implemented Modules

- Natural Language Interface
- Email Automation
- Scheduled Task Automation
- Intelligent Context Preloading & Fetch/Fallback
- Delegated Retrieval-Augmented Generation
- Dynamic Tool Selection ("RAG for Tools")
- Runtime MCP Server Registration
- Local Filesystem MCP Server
- JWT Session Management
- Dashboard & Monitoring

---

## Future Improvements

- Multi-agent collaboration
- Workflow visualization
- Multi-User enterprise controls & authentication flows
- Hybrid connectivity optimizations
- Calendar & CRM integrations
- Slack & Microsoft Teams support
- Kubernetes scaling

---

## Authors

- **Shrey Mhatre**
- Abuzaid Khan
- Karan Chand


Department of Artificial Intelligence & Machine Learning

SIES Graduate School of Technology

---

## License

This project was developed as part of the Bachelor of Engineering (Artificial Intelligence & Machine Learning) major project at SIES Graduate School of Technology.
