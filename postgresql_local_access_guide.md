# PostgreSQL Local Access Guide (Windows CMD)

A quick step-by-step reference for starting the local PostgreSQL 18 service on Windows, connecting via `psql`, and querying database tables (`fastapi_db` / `products`).

---

## Environment Details

| Setting | Value |
| :--- | :--- |
| **OS** | Windows |
| **Service Name** | `postgresql-x64-18` |
| **PostgreSQL Version** | `18.7` |
| **`psql` Path** | `C:\Program Files\PostgreSQL\18\bin\psql.exe` |
| **Host & Port** | `localhost:5432` |
| **Default User** | `postgres` |
| **Target Database** | `fastapi_db` |
| **Target Table** | `products` |

---

## Step-by-Step Workflow

### 1. Open Command Prompt as Administrator
1. Press the **Windows** key and type `cmd`.
2. Right-click **Command Prompt** and select **Run as administrator**.

---

### 2. Start and Verify the PostgreSQL Service
Start the PostgreSQL service (if it is already running, Windows will display `The requested service has already been started`):

```cmd
net start postgresql-x64-18
```

Verify that the service `STATE` is `RUNNING`:

```cmd
sc query postgresql-x64-18
```

Confirm PostgreSQL is actively listening on port `5432`:

```cmd
netstat -ano | findstr :5432
```

---

### 3. Connect to PostgreSQL via `psql`
Run the `psql` client and enter the `postgres` user password when prompted:

```cmd
"C:\Program Files\PostgreSQL\18\bin\psql.exe" -U postgres -h localhost -p 5432
```

Once authenticated, your terminal prompt changes to:

```text
postgres=#
```

---

### 4. List Available Databases
View all databases on the local server (`fastapi_db`, `vision_db`, `postgres`, etc.):

```sql
\l
```

---

### 5. Connect to Your Target Database
Switch from `postgres` to `fastapi_db`:

```sql
\c fastapi_db
```

Your prompt updates to confirm the active database:

```text
fastapi_db=#
```

---

### 6. Inspect Tables and Query Data
List all tables inside `fastapi_db`:

```sql
\dt
```

Fetch all records from the `products` table:

```sql
SELECT * FROM products;
```

---

## Quick Reference Cheat Sheet

### Windows CMD Commands
```cmd
net start postgresql-x64-18
sc query postgresql-x64-18
netstat -ano | findstr :5432
"C:\Program Files\PostgreSQL\18\bin\psql.exe" -U postgres -h localhost -p 5432
```

### `psql` Meta-Commands & SQL Queries
```sql
\l                          -- List all databases
\c fastapi_db               -- Switch to fastapi_db
\dt                         -- List tables in the current database
\d products                 -- Describe columns and data types of products
SELECT * FROM products;     -- View all rows in products
SELECT COUNT(*) FROM products; -- Count total rows in products
\q                          -- Exit psql
```