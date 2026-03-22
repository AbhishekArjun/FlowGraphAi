# Graph + LLM Query System (Production Level)

An advanced, end-to-end system that converts natural language business queries into SQL, executes them against a SQLite database, and returns human-readable answers along with a 2D interactive graph visualization.

## Architecture

- **Backend**: FastAPI (Python)
- **Database**: SQLite
- **LLM**: Gemini 1.5 Pro via `google-generativeai`
- **Graph Layer**: NetworkX (Python backend) + ForceGraph2D (React frontend)

## Application Flow
`User Query → LLM → SQL → Database Execution → Result → LLM → Natural Language Answer`

## Features

- **Robust Guardrails**: Blocks non-business queries (e.g. movies, songs, weather).
- **Clean Architecture**: Separated concerns via `api`, `services`, `db`, and `utils` layers.
- **Dynamic SQL Generation**: Uses structured prompting to only query known database tables (orders, deliveries, invoices, payments).
- **Interactive UI**: A sleek dark-mode React UI showing the full chat history, execution time, raw SQL (expandable), and an interactive Force Graph.

## Key Decisions
- **Why SQLite?**: Extremely fast for local prototyping, easy to convert DataFrames to SQL instantly, and requires zero installation overhead.
- **Why NetworkX?**: Serves as a perfectly lightweight abstraction for defining graph topologies without the overhead of spinning up Neo4j for a simpler dataset.
- **Why Gemini?**: Generous free tier and excellent performance on Text-to-SQL tasks.

## Setup Instructions

1. Obtain a Gemini API Key from Google AI Studio.
2. Open `backend/config.py` and replace `"YOUR_API_KEY"` or set the `GEMINI_API_KEY` environment variable.

### Running Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```
*Wait for the "Data loaded successfully" message before querying.*

### Running Frontend
Open `frontend/index.html` in your favorite modern browser, or serve it locally:
```bash
cd frontend
python -m http.server 3000
```
Then navigate to `http://localhost:3000`.

## Future Work
- **Neo4j Integration**: Upgrade graph storage to Neo4j.
- **Vector Search**: Use embeddings to handle fuzzy matching for product/customer names.
- **Semantic Layer**: Pre-compute more complex aggregations.
