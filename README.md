# FastAPI Basic Structure

## Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Run

```bash
uvicorn app.main:app --reload
```

## Endpoints

- `GET /`
- `GET /health`
