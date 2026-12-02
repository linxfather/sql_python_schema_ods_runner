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

CREATE TABLE IF NOT EXISTS teacher (
    id SERIAL NOT NULL ,
    first_name VARCHAR NOT NULL ,
    middle_name VARCHAR NOT NULL ,
    last_name VARCHAR NOT NULL ,
    CONSTRAINT "pk_teacher" PRIMARY KEY ("id")
);

CREATE TABLE IF NOT EXISTS student (
    id SERIAL NOT NULL ,
    first_name VARCHAR NOT NULL ,
    middle_name VARCHAR NOT NULL ,
    last_name VARCHAR NOT NULL ,
    birthday DATE NOT NULL ,
    address VARCHAR NOT NULL ,
    CONSTRAINT "pk_student" PRIMARY KEY ("id")
);

CREATE TABLE IF NOT EXISTS subject (
    id SERIAL NOT NULL ,
    name VARCHAR NOT NULL ,
    CONSTRAINT "pk_subject" PRIMARY KEY ("id")
);
