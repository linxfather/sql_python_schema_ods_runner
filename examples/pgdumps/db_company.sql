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
