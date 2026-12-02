# ODS to PGSQL db dump generator

![project-stack](examples/project_stack.png)

The project for converting database schemas from *.ods files into PostgreSQL dumps.

## Features:

- Creating JSON from ODS
- Creating SQL from JSON
- Simple syntax for database schema
- MANY TO ONE relation support
- INDEX support
- PRIMARY INDEX support
- Multiple databases on 1 ODS sheet

## Stack

- Linux
- LibreOffice
- Python 3.10+
- docker
- PostgreSQL

## ODS Database Schema

See syntax inside the "ods" files

See [doc2_relation.ods](examples/doc2_relation.ods)

![doc2-file](examples/doc2_relation.png)

## SQL Out example - db_school

![doc1-file](examples/db_shool.png)

```SQL
SELECT 'CREATE DATABASE db_school' 
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'db_school')\gexec
\c db_school
CREATE TABLE IF NOT EXISTS schedule (
    id SERIAL NOT NULL ,
    date DATE NOT NULL ,
    class INT NULL REFERENCES class(id) ON DELETE SET NULL,
    number_pair INT NULL REFERENCES timepair(id) ON DELETE SET NULL,
    teacher INT NULL REFERENCES teacher(id) ON DELETE SET NULL,
    subject INT NULL REFERENCES subject(id) ON DELETE SET NULL,
    classroom INT NOT NULL ,
    CONSTRAINT "pk_schedule" PRIMARY KEY ("id")
);

CREATE TABLE IF NOT EXISTS class (
    id SERIAL NOT NULL ,
    name VARCHAR NOT NULL ,
    CONSTRAINT "pk_class" PRIMARY KEY ("id")
);

CREATE TABLE IF NOT EXISTS timepair (
    id SERIAL NOT NULL ,
    start_pair TIME NOT NULL ,
    end_pair TIME NOT NULL ,
    CONSTRAINT "pk_timepair" PRIMARY KEY ("id")
);

CREATE TABLE IF NOT EXISTS student_in_class (
    id SERIAL NOT NULL ,
    class INT NULL REFERENCES class(id) ON DELETE SET NULL,
    student INT NULL REFERENCES student(id) ON DELETE SET NULL,
    CONSTRAINT "pk_student_in_class" PRIMARY KEY ("id")
);
-- ... see more at examples/db_school.sql
```
## SQL Out example - db_company

```SQL
SELECT 'CREATE DATABASE db_company' 
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'db_company')\gexec
\c db_company
CREATE TABLE IF NOT EXISTS company (
    company_id SERIAL NOT NULL ,
    company_name VARCHAR NOT NULL ,
    CONSTRAINT "pk_company" PRIMARY KEY ("company_id")
);

CREATE TABLE IF NOT EXISTS contract (
    contract_id SERIAL NOT NULL ,
    contract_number VARCHAR NOT NULL ,
    CONSTRAINT "pk_contract" PRIMARY KEY ("contract_id")
);

CREATE TABLE IF NOT EXISTS company_contract (
    company_id INT NOT NULL REFERENCES company(company_id) ON DELETE CASCADE,
    contract_id INT NOT NULL REFERENCES contract(contract_id) ON DELETE CASCADE
);
CREATE INDEX IF NOT EXISTS "idx_company_contract_company_id" ON company_contract(company_id);
CREATE INDEX IF NOT EXISTS "idx_company_contract_contract_id" ON company_contract(contract_id);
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

