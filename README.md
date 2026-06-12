# Local AI CV Data Extractor - Hybrid Microservice Architecture

A high-performance, fully offline resume parsing and application management backend. The system processes unstructured PDF resumes using a local Large Language Model (LLM), extracts structured professional data, and persists it into a relational SQL database.

Built to eliminate cloud LLM API costs and ensure 100% data privacy for enterprise recruitment systems.

## Tech Stack & Architecture

- **Backend Framework:** FastAPI (Python) - Asynchronous, high-performance REST API.
- **AI Inference Engine:** Ollama running `gemma2:2b` locally on an Nvidia RTX 3050 GPU.
- **Database:** SQLite - Light-weight relational database using parameterized queries for SQL Injection prevention.
- **Data Engineering:** `pypdf` for binary PDF stream decoding and `io.BytesIO` for secure in-memory file processing.

The project follows the **Separation of Concerns (SoC)** principle, decoupled into modular components:
1. `backend.py`: The API routing orchestrator.
2. `ai_service.py`: LLM prompt engineering and strict JSON output enforcement.
3. `database.py`: Data persistence layer with automated schema initialization.

## Features

- **Asynchronous File Upload:** Seamless handling of multipart PDF uploads via HTTP POST.
- **Strict JSON Enforcement:** Guarantees 100% structured data formatting using Ollama's native JSON mode.
- **Hybrid Data Storage:** Combines relational structures (Name, Email, Timestamps) with flexible JSON document columns.
- **Partial Match Search API:** Server-side indexed lookup for applicant management.

## Installation & Local Setup

### Prerequisites
- Python 3.10+
- Ollama installed locally with `gemma2:2b` pulled (`ollama pull gemma2:2b`)

### Setup Instructions
1. Clone the repository:
   ```bash
   git clone <your-github-repo-url>
   cd local_ai_cv_data_extractor
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # On Windows:
   .venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install fastapi uvicorn python-multipart pypdf ollama
   ```
4. Run the production-ready Uvicorn server:
   ```bash
   uvicorn backend:app --reload
   ```
5. Open your browser and navigate to `http://127.0.0.1:8000/docs` to explore the interactive Swagger UI.

## API Endpoints Preview

- `POST /analyze-cv` - Uploads binary PDF, triggers local AI extraction, and saves record to DB.
- `GET /search?name={query}` - Performs an SQL `LIKE` query to find applicants by name.