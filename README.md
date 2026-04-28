# Sentiment Analysis Intelligence Platform

Production-oriented scaffold for a Django + Angular sentiment analysis system.

## Prerequisites

- Python 3.12+
- Node.js 22+
- Docker + Docker Compose

## Local setup

1. Clone the repository.
2. Copy the environment template and fill values:
   ```bash
   cp .env.example .env
   ```
3. Start infrastructure and apps with Docker:
   ```bash
   cd docker
   docker compose up --build
   ```
4. Backend API: `http://localhost:8000/api/health/`
5. Frontend app: `http://localhost:4200`

## Backend (without Docker)

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Frontend (without Docker)

```bash
cd frontend
npm install
npm run start
```
