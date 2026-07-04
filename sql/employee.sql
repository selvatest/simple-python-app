create database employee_db;
use employee_db;
CREATE TABLE employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    email VARCHAR(100),
    department VARCHAR(50)
);

INSERT INTO employees (first_name, last_name, email, department) VALUES
('John', 'Doe', 'john@company.com', 'Engineering'),
('Jane', 'Smith', 'jane@company.com', 'HR'),
('Mike', 'Brown', 'mike@company.com', 'Finance');

select * from employees