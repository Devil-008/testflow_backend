# TaskFlow Backend

Lightweight Flask + SQLAlchemy + SQLite REST API for **TaskFlow** (Phase 1 starter).

## Endpoints
- `GET /api/health` — Service health check
- `GET /api/tasks` — List tasks
- `POST /api/tasks` — Create a new task

## Run Locally
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
pytest
python run.py
```

Default port: `5001` (override via `PORT` env var).
