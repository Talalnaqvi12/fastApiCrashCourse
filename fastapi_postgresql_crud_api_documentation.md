# FastAPI + PostgreSQL CRUD API

A FastAPI backend integrated with PostgreSQL using SQLAlchemy ORM and Pydantic for request validation, response serialization, and persistent database storage.

---

## Project Architecture

The application separates database configuration, ORM table definitions, Pydantic schemas, and HTTP endpoints across four core files:

| File | Responsibility | Key Components |
| :--- | :--- | :--- |
| `database.py` | Configures the PostgreSQL connection engine, session factory, declarative base, and request session dependency | `create_engine`, `SessionLocal`, `Base`, `get_db()` |
| `database_model.py` | Defines SQLAlchemy ORM models mapping Python classes to PostgreSQL tables | `ProductDB` (`products` table) |
| `models.py` | Defines Pydantic schemas for validating incoming requests and serializing outgoing responses | `ProductCreate`, `Products` |
| `main.py` | Initializes database tables, seeds initial data if empty, and exposes FastAPI routes | `FastAPI()`, `Depends(get_db)`, CRUD routes |

---

## Prerequisites

* **Python 3.10+**
* **PostgreSQL 18** (running locally on `localhost:5432`)
* Python packages:
  ```bash
  pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic
  ```
  *(Or `psycopg[binary]` if using the `postgresql+psycopg://` driver URL.)*

---

## Database Setup (`PostgreSQL` & `psql`)

SQLAlchemy automatically creates **tables** inside an existing database, but the database itself (`fastapi_db`) must exist first.

### 1. Create the Database
Connect to PostgreSQL via `psql` in PowerShell:
```powershell
& "C:\Program Files\PostgreSQL\18\bin\psql.exe" -U postgres -h localhost -p 5432 -d postgres
```

Create `fastapi_db` if it does not exist:
```sql
CREATE DATABASE fastapi_db;
```

### 2. Useful `psql` Inspection Commands
* **List all databases:** `\l`
* **Connect to `fastapi_db`:** `\c fastapi_db`
* **List tables in the active database:** `\dt`
* **Inspect `products` table schema:** `\d products`
* **View all rows in `products`:** `SELECT * FROM products;`
* **Toggle vertical expanded display:** `\x`
* **Exit `psql`:** `\q`

#### Quick One-Liner Check from PowerShell
```powershell
& "C:\Program Files\PostgreSQL\18\bin\psql.exe" -U postgres -h localhost -p 5432 -d fastapi_db -c "SELECT * FROM products;"
```

---

## Running the Application

1. Navigate to the project directory:
   ```powershell
   cd D:\Backup\fastApiCrashCourse
   ```
2. Start the FastAPI development server with Uvicorn:
   ```powershell
   uvicorn main:app --reload
   ```
3. Open the interactive Swagger UI documentation in your browser:
   * **Swagger UI:** `http://127.0.0.1:8000/docs`
   * **ReDoc:** `http://127.0.0.1:8000/redoc`

---

## How the Data & Session Lifecycle Works

1. **Startup & One-Time Seeding (`main.py`):**
   * `Base.metadata.create_all(bind=engine)` creates the `products` table if it does not already exist.
   * A temporary `SessionLocal()` session checks `db.query(ProductDB).count() == 0`. If empty, it seeds initial product rows into PostgreSQL and closes the session.
2. **Per-Request Session Injection (`get_db`):**
   * Routes requiring database access declare `db: Session = Depends(get_db)`.
   * FastAPI opens a new `SessionLocal()` session per HTTP request, yields `db` to the endpoint, and closes it automatically in the `finally` block.
3. **ORM & Schema Mapping:**
   * **`ProductCreate`** validates incoming JSON payloads without an `id` field (PostgreSQL auto-generates primary keys).
   * **`ProductDB`** maps validated fields to columns in the `products` table.
   * **`Products`** uses `ConfigDict(from_attributes=True)` to serialize SQLAlchemy `ProductDB` instances back into JSON responses.

---

## API Endpoints

### `GET /products`
Returns the configured list of products.

### `POST /products`
Validates a new product, saves it to PostgreSQL (`db.add` -> `db.commit` -> `db.refresh`), and returns the created record with its generated `id`.

**Request Body:**
```json
{
  "name": "Mechanical Keyboard",
  "price": 89.99,
  "description": "RGB backlit mechanical keyboard with blue switches",
  "quantity": 75
}
```

**Response (`201 Created`):**
```json
{
  "id": 4,
  "name": "Mechanical Keyboard",
  "price": 89.99,
  "description": "RGB backlit mechanical keyboard with blue switches",
  "quantity": 75
}
```

### `GET /product/{id}`
Queries PostgreSQL for a single product matching `id`. Returns `404 Not Found` if no matching row exists in the `products` table.