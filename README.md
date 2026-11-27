# Employee Management System

## Project Overview
The Employee Management System is a Python-based desktop application developed using Tkinter and MySQL. It helps users manage employee records through a simple graphical user interface.

## Features
- Add new employee records.
- Display all employee records.
- Remove employees using Employee ID.
- Promote employees by updating their designation and salary.
- Input validation and confirmation messages.
- MySQL database integration.

## Technologies Used
- Python
- Tkinter
- MySQL
- mysql-connector-python

## Database Setup
1. Open MySQL Workbench.
2. Create a database named `employee_management`.
3. Execute the following SQL query:

```sql
CREATE TABLE employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INT NOT NULL,
    department VARCHAR(100) NOT NULL,
    salary DECIMAL(10,2) NOT NULL,
    designation VARCHAR(100) NOT NULL
);
```

## Installation

1. Install Python and MySQL.
2. Install the required package:

```bash
pip install mysql-connector-python
```

3. Update MySQL credentials in `database.py`.
4. Run the application:

```bash
python main.py
```

## Project Structure

- `main.py` – Tkinter graphical user interface.
- `database.py` – MySQL database connection.
- `employee.py` – Employee database operations.
- `requirements.txt` – Project dependencies.

## Author
Priyanshu Solanki