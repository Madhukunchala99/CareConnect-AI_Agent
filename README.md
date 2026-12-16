# CareConnect AI Agent 🏥

### AI-Powered Healthcare Patient Support Assistant

CareConnect AI Agent is an intelligent healthcare patient support application designed to answer general hospital-related queries through natural language conversations.

It combines **Google Gemini, Retrieval-Augmented Generation (RAG), LangGraph, ChromaDB, and FastAPI** to provide context-aware responses using a predefined hospital knowledge base.

The project focuses on improving how patients access hospital information through an AI-powered conversational interface.

---

## 1. Project Overview

Patients often need information about hospital services, appointment procedures, billing policies, department details, and general patient guidelines.

Finding this information can sometimes require multiple calls or manual searches.

CareConnect addresses this challenge through an AI-powered patient support agent that:

- Understands natural language questions.
- Retrieves relevant information from hospital documents.
- Generates responses using Google Gemini.
- Maintains conversational context for follow-up questions.
- Identifies potential emergency-related queries.
- Provides relevant source information alongside answers.

The application uses an interactive web interface connected to a FastAPI backend.

## 2. Key Features

### AI-Powered Conversational Support
- Natural language interaction with patients.
- Context-aware responses.
- Follow-up question understanding.
- Simple and readable answers.

### Retrieval-Augmented Generation (RAG)
- Retrieves relevant information from hospital knowledge documents.
- Uses Google Gemini embeddings.
- Stores and searches document vectors using ChromaDB.
- Grounds AI responses in the available knowledge base.
- Reduces unsupported or invented information.

### Agent Workflow with LangGraph
- Structured AI agent execution.
- Query classification.
- Emergency keyword detection.
- Conditional workflow routing.
- Response generation using the retrieved context.

### Emergency Query Detection
- Identifies configured emergency-related keywords.
- Assigns emergency priority.
- Provides immediate medical assistance guidance.
- Bypasses normal AI response generation for detected emergencies.

### Conversation Management
- Maintains conversation history using session IDs.
- Supports contextual follow-up questions.
- Allows users to start a new conversation.

### Interactive Frontend
- Responsive CareConnect interface.
- Chat widget with suggested questions.
- Message history and loading indicators.
- Hospital information presentation.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| AI Model | Google Gemini |
| LLM Integration | LangChain |
| Agent Framework | LangGraph |
| Embedding Model | Gemini Embedding |
| RAG Framework | LangChain |
| Vector Database | ChromaDB |
| Backend | FastAPI |
| Frontend | HTML, CSS, JavaScript |
| API Testing | Pytest |
| Development Environment | VS Code |

## 4. System Architecture

The application follows a modular architecture.

```text
                  USER
                    |
                    v
          CARECONNECT FRONTEND
             HTML / CSS / JS
                    |
                    v
              FASTAPI
                    |
                    v
             LANGGRAPH AGENT
                    |
          +---------+---------+
          |                   |
          v                   v
     QUERY                  EMERGENCY
  CLASSIFICATION             CHECK
          |                   |
          |             Emergency detected
          |                   |
          v                   v
       RAG RETRIEVAL       SAFETY RESPONSE
          |
          v
       CHROMADB
          |
          v
   HOSPITAL KNOWLEDGE BASE
          |
          v
      GEMINI LLM
          |
          v
   CONTEXTUAL RESPONSE
          |
          v
       USER RESPONSE
```

## 5. RAG Implementation

Retrieval-Augmented Generation improves response relevance by providing the language model with information retrieved from the hospital knowledge base.

The workflow consists of:

**Step 1: Document Loading**

Hospital information documents are loaded from the knowledge base.

**Step 2: Text Splitting**

Documents are divided into smaller chunks using a recursive text splitter.

**Step 3: Embedding Generation**

Google Gemini embeddings convert text chunks into numerical vector representations.

**Step 4: Vector Storage**

ChromaDB stores the embeddings for similarity-based retrieval.

**Step 5: Information Retrieval**

When a user asks a question, the system retrieves relevant document chunks.

**Step 6: Answer Generation**

The retrieved context and conversation history are passed to Gemini to generate a grounded response.

## 6. LangGraph Agent Workflow

LangGraph manages the execution of the healthcare support agent.

The workflow includes:

1. Query classification.
2. Priority assignment.
3. Emergency keyword checking.
4. Conditional routing.
5. RAG-based response generation.
6. Final response delivery.

This structured workflow separates query handling, safety checks, and response generation.

## 7. Project Structure

```text
CareConnect-AI_Agent/
│
├── app/
│   ├── agents/
│   │   ├── agent.py
│   │   ├── graph.py
│   │   └── state.py
│   │
│   ├── api/
│   │   └── routes.py
│   │
│   ├── services/
│   │   ├── answer.py
│   │   ├── llm.py
│   │   ├── rag.py
│   │   └── tools.py
│   │
│   ├── knowledge_base/
│   │   ├── hospital_info.txt
│   │   ├── appointment_policy.txt
│   │   ├── billing_faq.txt
│   │   └── patient_guidelines.txt
│   │
│   ├── config.py
│   ├── main.py
│   └── models.py
│
├── careconnect_frontend/
│   ├── index.html
│   └── static/
│       ├── styles.css
│       └── app.js
│
├── data/
├── evaluation/
├── scripts/
├── tests/
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 8. Installation and Setup

### Prerequisites

- Python 3.12 or compatible Python version.
- Git.
- Google Gemini API key.
- VS Code or another Python development environment.

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/CareConnect-AI_Agent.git
cd CareConnect-AI_Agent
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a reference.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never upload your actual `.env` file or API key to GitHub.

### Step 5: Run the Application

```bash
python -m uvicorn app.main:app --reload
```

Open the application:

```text
http://127.0.0.1:8000
```

FastAPI interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## 9. API Information

### Chat Endpoint

**Endpoint:** `/chat`

**Method:** POST

**Purpose:** Sends a patient query to the healthcare AI agent and returns a generated response.

Example request:

```json
{
  "session_id": "demo-session-001",
  "message": "How can I book an appointment?"
}
```

Example response structure:

```json
{
  "session_id": "demo-session-001",
  "response": "You can request an appointment through hospital reception or authorized booking facilities.",
  "category": "appointment",
  "priority": "normal",
  "escalated": false,
  "sources": [
    "appointment_policy.txt"
  ],
  "latency_ms": 2500
}
```

*Response values are illustrative and may vary depending on the query and retrieved information.*

## 10. Testing

The project includes automated tests using Pytest.

Run the test suite:

```bash
python -m pytest -q
```

The current development test suite has successfully completed:

**8 passed, 0 failed.**

The tests cover API functionality, agent workflow, query classification, and emergency handling.

## 11. Performance Monitoring

The application includes timing measurements for:

- RAG document retrieval.
- Gemini response generation.
- Total answer generation time.

These measurements help identify performance bottlenecks and monitor response latency.

Actual response times vary depending on API availability, network conditions, and model processing.

## 12. Current Limitations

- Responses depend on the quality and coverage of the available hospital knowledge base.
- The application does not provide medical diagnosis or treatment recommendations.
- Emergency detection currently uses configured keywords and is not a substitute for emergency services.
- Appointment requests are explained to users; the application does not independently book or confirm appointments.
- Conversation history is maintained in application memory and is not a persistent patient record.
- The application is a prototype and is not designed for production clinical use.

## 13. Future Enhancements

Potential improvements include:

- Improved semantic query understanding.
- Better contextual retrieval and query rewriting.
- Expanded hospital knowledge coverage.
- More comprehensive evaluation of answer accuracy.
- Persistent and scalable conversation management.
- Improved monitoring and error handling.
- Additional safety evaluation and testing.

## 14. Disclaimer

CareConnect AI Agent is an educational and development prototype intended to demonstrate AI-powered healthcare information assistance.

It does not replace qualified medical professionals, clinical judgement, or official hospital communication channels.

No real patient records or clinical decisions should be handled through this prototype without appropriate security, privacy, validation, and regulatory safeguards.

---

## 15. Author

Developed as an AI and Machine Learning project demonstrating the integration of Large Language Models, Retrieval-Augmented Generation, agent workflows, and backend API development.

**Project:** CareConnect AI Agent

**Focus Areas:** Artificial Intelligence | Machine Learning | NLP | Generative AI | RAG | AI Agents | FastAPI

---

⭐ If you find this project interesting, consider giving the repository a star!
