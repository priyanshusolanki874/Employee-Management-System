from database import connect_database


# 1. Add Employee
def add_employee(name, age, department, salary, designation):

    connection = connect_database()

    if connection is None:
        raise Exception("Database connection failed!")

    cursor = connection.cursor()

    try:
        query = """
        INSERT INTO employees
        (name, age, department, salary, designation)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (name, age, department, salary, designation)

        cursor.execute(query, values)
        connection.commit()

        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


# 2. Remove Employee
def remove_employee(employee_id):

    connection = connect_database()

    if connection is None:
        raise Exception("Database connection failed!")

    cursor = connection.cursor()

    try:
        query = "DELETE FROM employees WHERE id = %s"

        cursor.execute(query, (employee_id,))
        connection.commit()

        return cursor.rowcount > 0

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


# 3. Promote Employee
def promote_employee(employee_id, new_designation, new_salary):

    connection = connect_database()

    if connection is None:
        raise Exception("Database connection failed!")

    cursor = connection.cursor()

    try:
        query = """
        UPDATE employees
        SET designation = %s, salary = %s
        WHERE id = %s
        """

        values = (new_designation, new_salary, employee_id)

        cursor.execute(query, values)
        connection.commit()

        return cursor.rowcount > 0

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


# 4. Display Employees
def display_employees():

    connection = connect_database()

    if connection is None:
        raise Exception("Database connection failed!")

    cursor = connection.cursor()

    try:
        cursor.execute("SELECT * FROM employees")

        employees = cursor.fetchall()

        return employees

    finally:
        cursor.close()
        connection.close()
