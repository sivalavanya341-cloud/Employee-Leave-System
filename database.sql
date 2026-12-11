CREATE DATABASE leave_management;

USE leave_management;

CREATE TABLE Employees (
    employee_id INT AUTO_INCREMENT PRIMARY KEY,
    employee_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    password VARCHAR(100)
);

CREATE TABLE Leave_Requests (
    leave_id INT AUTO_INCREMENT PRIMARY KEY,
    employee_id INT,
    leave_type VARCHAR(50),
    start_date DATE,
    end_date DATE,
    reason TEXT,
    status VARCHAR(20) DEFAULT 'Pending',
    FOREIGN KEY (employee_id)
    REFERENCES Employees(employee_id)
);

INSERT INTO Employees
(employee_name, email, password)
VALUES
('John', 'john@gmail.com', '1234'),
('Admin', 'admin@gmail.com', 'admin123');