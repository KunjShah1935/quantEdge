# QuantEdge – Institutional-Grade Algorithmic Trading & Backtesting Platform

QuantEdge is a modular, high-performance, full-stack platform designed for systematic algorithmic trading and historical simulations. This directory contains the complete foundation setup (**Module 1**) including core database connectors, dynamic configurations, centralized exception handlings, and a high-density, TradingView/Bloomberg-style React SPA.

---

## Folder Structure

The project conforms to the following workspace layout:

```text
quantEdge/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── routes/
│   │   │       └── system.py       # Home & Database-verified Health endpoints
│   │   ├── analytics/              # (Reserved for performance metrics calculation)
│   │   ├── core/
│   │   │   ├── config.py           # Pydantic v2 Environment configurations
│   │   │   ├── exceptions.py       # Centralized HTTP & unhandled exception mappings
│   │   │   └── logging.py          # Structured python stream logger setup
│   │   ├── database/
│   │   │   └── database.py         # SQLAlchemy 2.0 Engine & session providers
│   │   ├── indicators/             # (Reserved for technical calculation scripts)
│   │   ├── models/                 # (Reserved for database models declaration)
│   │   ├── portfolio/              # (Reserved for tracking strategies assets)
│   │   ├── schemas/                # (Reserved for Pydantic schemas)
│   │   ├── services/               # (Reserved for core algorithmic engines)
│   │   ├── strategies/             # (Reserved for user strategy scripts)
│   │   ├── utils/
│   │   └── main.py                 # FastAPI application entrypoint & middleware
│   ├── alembic/                    # Database schema migration versions
│   ├── alembic.ini                 # Migration config
│   ├── requirements.txt            # Python dependencies list
│   └── .env.example                # Template for environment settings
├── frontend/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   │   ├── Layout.tsx          # Sticky shell grid container
│   │   │   ├── Navbar.tsx          # Header (search, connection state, theme trigger)
│   │   │   └── Sidebar.tsx         # Responsive left menu links
│   │   ├── context/
│   │   │   └── ThemeContext.tsx    # Persistent Light/Dark theme provider
│   │   ├── pages/
│   │   │   ├── Dashboard.tsx       # Live area chart, execution feeds, pings
│   │   │   ├── Stocks.tsx          # Real-time tickers watchlist with filters
│   │   │   ├── Strategies.tsx      # Bot registry containing execution panels
│   │   │   ├── Backtests.tsx       # Simulator runner and historic registry
│   │   │   ├── Analytics.tsx       # Performance statistic ratios (Sharpe, drawdown)
│   │   │   └── Portfolio.tsx       # Allocations metrics and holdings weight
│   │   ├── App.tsx                 # Client routers, QueryClient and Theme wrappers
│   │   ├── index.css               # Tailwind CSS imports & base styles
│   │   └── main.tsx                # Client boot script
│   ├── vite.config.ts              # Vite configurations with Tailwind v4 compiler
│   └── package.json                # Frontend package configurations
└── README.md                       # Setup and installation instructions
```

---

## Technical Stack

* **Backend**: Python 3.12+, FastAPI, PostgreSQL, SQLAlchemy 2.0, Alembic, Pydantic v2.
* **Frontend**: React 19, TypeScript, Vite, Tailwind CSS v4, Axios, TanStack Query (React Query) v5, Recharts, Lucide React icons.

---

## Backend Installation & Setup

Ensure that you have python installed (version 3.12 or newer) and a PostgreSQL database server running.

### 1. Set Up Virtual Environment & Packages
Open a terminal in the `backend/` folder:

```bash
cd backend

# Create virtual environment if not present
python -m venv venv

# Activate virtual environment
# On Windows PowerShell:
.\venv\Scripts\Activate.ps1
# On Windows CMD:
.\venv\Scripts\activate.bat
# On macOS/Linux:
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### 2. Configure Environment Variables
Copy `.env.example` into a new file named `.env`:

```bash
cp .env.example .env
```

Open `.env` and adjust variables to match your local setup:
- Set `DATABASE_URL` with your PostgreSQL username, password, and port (e.g., `postgresql://postgres:0209@localhost:5432/quantedge`).
- Adjust `SECRET_KEY` and ensure `DEBUG` is set to `True` for hot-reload logging.

### 3. Run Database Migrations
Initialize the tracking tables:

```bash
alembic upgrade head
```

### 4. Boot the FastAPI Server
Launch the development server:

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Verify endpoints:
- Swagger Docs: [http://localhost:8000/docs](http://localhost:8000/docs)
- Home API check: [http://localhost:8000/](http://localhost:8000/)
- Database Connection Ping: [http://localhost:8000/health](http://localhost:8000/health)

---

## Frontend Installation & Setup

### 1. Install Node Dependencies
Open a separate terminal in the `frontend/` directory:

```bash
cd frontend
npm install
```

### 2. Launch the Vite Development Server
Run:

```bash
npm run dev
```

Open the platform dashboard in your browser:
* URL: [http://localhost:5173/](http://localhost:5173/)

---

## Code Quality & Architecture

* **中央エラーハンドリング (Exceptions)**: All HTTP, data validation, and unhandled system errors are captured by custom interceptors in `backend/app/core/exceptions.py` returning sanitised flat structures.
* **環境設定 (Centralized Settings)**: Application variables are validated using Pydantic models inside `backend/app/core/config.py`.
* **接続確認 (Health Checks)**: The `/health` route runs an active SQLAlchemy statement (`SELECT 1`) to check the DB connection status.
* **テーマ (Dual Theme)**: The React client supports seamless dark/light toggle switches with localStorage persistence.
