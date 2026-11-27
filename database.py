import mysql.connector
from mysql.connector import Error


def connect_database():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Priyanshu@123",
            database="employee_management"
        )

        if connection.is_connected():
            print("Database connected successfully!")
            return connection

    except Error as e:
        print("Database connection failed:", e)

    return None