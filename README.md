# 💱 Exchange Currency API

REST API for working with currency exchange rates:

- Get the list of available currencies  
- Get currency details by code  
- Calculate exchange values  
- User registration  
- JWT authentication  

The project is built with FastAPI and PostgreSQL.

---

## 🚀 Technologies

- FastAPI  
- PostgreSQL  
- SQLAlchemy (async)  
- asyncpg  
- Alembic  
- Loguru  
- Pytest  
- Docker  

---

## 🐳 Running with Docker

### 1. Create a `.env` file:


DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=db
SECRET_KEY=your_secret_key
ALGORITHM=your_algorithm
API_URL=https://www.cnb.cz/cs/financni_trhy/devizovy_trh/kurzy_devizoveho_trhu/denni_kurz.xml

TEST_DATABASE_URL=postgresql+asyncpg://user:password@db:5432/test_db


### 2. Start containers:


docker-compose up --build


### 3. The API will be available at:


http://localhost:8000


Swagger documentation:


http://localhost:8000/docs


---

## 🖥 Running without Docker

### 1. Create a virtual environment:


python -m venv .venv
source .venv/bin/activate


### 2. Install dependencies:


pip install -r requirements.txt


### 3. Create a PostgreSQL database

Make sure your database is running and environment variables are configured correctly.

### 4. Run the server:


uvicorn main:app --reload


---

## 🗄 Database Migrations (Alembic)

Create a migration:


alembic revision --autogenerate -m "init"


Apply migrations:


alembic upgrade head


---

## 🧪 Running Tests

Run tests with:


pytest -v


Tests use a separate test database.

---

## 📌 API Overview

### 🔐 Authentication
- `POST /auth/register/`
- `POST /auth/login/`

### 💱 Currencies
- `GET /currencies/`
- `GET /currencies/{code}`
- `GET /exchange/{code}?value=100`

---

## 📁 Project Structure
```
.
├── alembic.ini
├── docker-compose.yml
├── Dockerfile
├── logs
│   └── app.log
├── main.py
├── project
│   ├── app
│   │   ├── api
│   │   │   ├── endpoints
│   │   │   │   ├── auth.py
│   │   │   │   ├── currency.py
│   │   │   │   └── __init__.py
│   │   │   ├── __init__.py
│   │   │   ├── models
│   │   │   │   ├── __init__.py
│   │   │   │   └── user.py
│   │   │   └── schemas
│   │   │       └── schemas.py
│   │   ├── backend
│   │   │   ├── db_depends.py
│   │   │   └── db.py
│   │   ├── core
│   │   │   ├── config.py
│   │   │   ├── __init__.py
│   │   │   ├── logging_config.py
│   │   │   └── security.py
│   │   ├── __init__.py
│   │   ├── migrations
│   │   │   ├── env.py
│   │   │   ├── README
│   │   │   ├── script.py.mako
│   │   │   └── versions
│   │   │       └── 77f05efe7aab_init.py
│   │   ├── tests
│   │   │   ├── conftest.py
│   │   │   ├── __init__.py
│   │   │   ├── test_endpoints.py
│   │   │   └── test_registry.py
│   │   └── utils
│   │       ├── external_api.py
│   │       └── __init__.py
│   └── __init__.py
├── pyproject.toml
├── README.md
├── requirements.txt
└── structure.txt
```

---

## 📝 Logging

The project uses **Loguru** for logging.

Each HTTP request is assigned a unique `request_id` to simplify debugging and tracing.

---

## 📌 Author

Oleg Malkhasian
