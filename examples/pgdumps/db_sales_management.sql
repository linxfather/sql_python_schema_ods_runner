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