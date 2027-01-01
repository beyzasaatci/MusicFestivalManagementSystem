# Music Festival Management System

A full-stack web application for running music festivals: customers browse festivals and buy tickets, while staff and administrators manage line-ups, venues, sales and check-in. The customer-facing site is branded **Frequency**.

## Features

**Customers**
- Register, log in and browse festivals, editions and performance schedules
- Reserve tickets, place orders and pay
- View purchased tickets

**Staff and administrators**
- Manage festivals, editions, days, venues and stages
- Manage artists, genres and performances
- Define ticket types, prices and sales windows
- Process refunds
- Manage staff accounts and assignments
- Check tickets in by ticket code

**Under the hood**
- JWT authentication with Argon2 password hashing and role checks
- Unpaid reservations expire automatically through a background task
- A SQL Server application lock keeps that task safe across multiple API workers

## Tech stack

| Layer | Technologies |
|---|---|
| Frontend | React 19, TypeScript, Vite, Tailwind CSS, React Router |
| Backend | Python, FastAPI, Pydantic, PyJWT |
| Database | Microsoft SQL Server (T-SQL, stored procedures) through pyodbc |

## Project structure

```text
├── backend/
│   ├── app/
│   │   ├── routers/      # API endpoints
│   │   ├── services/     # Reservation expiry and status sync
│   │   ├── database.py   # SQL Server connection
│   │   ├── security.py   # Passwords and JWT
│   │   └── main.py
│   ├── .env.example
│   └── requirements.txt
└── frontend/
    └── src/              # React pages
```

## Getting started

### Prerequisites

- Python 3.10+
- Node.js 22+
- Microsoft SQL Server and ODBC Driver 18
- The project database

> **Note:** The database script (tables and stored procedures) is not in this repository yet, and the API does not start without the database.

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env          # then fill in your own values
uvicorn app.main:app --reload
```

The API runs at <http://127.0.0.1:8000>, with interactive docs at `/docs`.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open <http://localhost:5173>.

Turkish setup notes: [KURULUM.md](./KURULUM.md)
