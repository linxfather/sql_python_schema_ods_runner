# ODS to PGSQL db dump generator

The project for converting database schemas from *.ods files into PostgreSQL dumps.

## ODS Database Schema

![doc1-file](examples/doc1.png)

## SQL Output

```SQL
SELECT 'CREATE DATABASE db_sales_management'
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'db_sales_management')\gexec
\c db_sales_management
CREATE TABLE IF NOT EXISTS departments (
    id SERIAL NOT NULL,
    name VARCHAR NOT NULL,
    CONSTRAINT "PK_departments" PRIMARY KEY ("id")
);
CREATE TABLE IF NOT EXISTS employees (
    id SERIAL NOT NULL,
    name VARCHAR NOT NULL,
    department_id INT NOT NULL,
    manager_id INT NOT NULL,
    salary DECIMAL(10, 2) NOT NULL,
    hired_at TIMESTAMP NOT NULL,
    CONSTRAINT "PK_employees" PRIMARY KEY ("id")
);
CREATE TABLE IF NOT EXISTS logins (
    user_id INT NOT NULL,
    logged_at TIMESTAMP NOT NULL
);
CREATE TABLE IF NOT EXISTS customers (
    id SERIAL NOT NULL,
    name VARCHAR NOT NULL,
    registered_at TIMESTAMP NOT NULL,
    CONSTRAINT "PK_customers" PRIMARY KEY ("id")
);
CREATE TABLE IF NOT EXISTS orders (
    id SERIAL NOT NULL,
    customer_id INT NOT NULL,
    employee_id INT NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    created_at TIMESTAMP NOT NULL,
    CONSTRAINT "PK_orders" PRIMARY KEY ("id")
);
```
## Project initialization

- Go to the project directory
- `chmod +x bin/pythonScript`
- `bin/pythonScript init_venv`
- `source .venv/bin/activate`
- `bin/pythonScript pip_install`

## Run an example

- Go to the project directory
- `chmod +x examples/doc_to_pgdump`
- `cp examples/doc1.ods examples/doc2.ods`
- Open `doc2.ods` at Libre office and make your changes
- `examples/doc_to_pgdump examples/doc2.ods`

See files at [examples](examples/)

## Upload Dumps to PostgreSQL

- `docker compose up -d`
- Install the client for Debian Linux
    - `apt update && apt install -y postgresql-client`
- Go to the project directory
- Log in to psql
    - `PGPASSWORD=admin1_password psql -h 127.0.0.1 -p 5432 -U admin1`
- `\i examples/pgdumps/db_airline.sql`
- `\i examples/pgdumps/db_sales_management.sql`
- Show databases `\list`
- Select database
- `\c db_airline`
- Show tables
- `\dt`

![psql-output](examples/db_list.png)

## License
- [MIT](LICENSE.md)

