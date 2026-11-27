
import tkinter as tk
from tkinter import ttk, messagebox

from employee import (
    add_employee,
    remove_employee,
    promote_employee,
    display_employees
)


root = tk.Tk()
root.title("Employee Management System")
root.geometry("950x600")
root.config(bg="#f2f4f7")


# Heading
title = tk.Label(
    root,
    text="Employee Management System",
    font=("Arial", 22, "bold"),
    bg="#f2f4f7",
    fg="#263238"
)
title.pack(pady=15)


# Input Frame
form_frame = tk.Frame(root, bg="white", padx=20, pady=15)
form_frame.pack(pady=10, padx=20, fill="x")


# Input Fields
labels = ["Name", "Age", "Department", "Salary", "Designation"]
entries = {}

for i, label in enumerate(labels):

    tk.Label(
        form_frame,
        text=label,
        bg="white",
        font=("Arial", 11)
    ).grid(row=i // 3 * 2, column=i % 3, padx=10, pady=5, sticky="w")

    entry = tk.Entry(form_frame, font=("Arial", 11), width=25)
    entry.grid(row=i // 3 * 2 + 1, column=i % 3, padx=10, pady=5)

    entries[label] = entry


# Employee ID Input
tk.Label(
    form_frame,
    text="Employee ID",
    bg="white",
    font=("Arial", 11)
).grid(row=4, column=0, padx=10, pady=5, sticky="w")

id_entry = tk.Entry(form_frame, font=("Arial", 11), width=25)
id_entry.grid(row=5, column=0, padx=10, pady=5)


# Table Frame
table_frame = tk.Frame(root)
table_frame.pack(padx=20, pady=15, fill="both", expand=True)


columns = ("ID", "Name", "Age", "Department", "Salary", "Designation")

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=130, anchor="center")

tree.pack(fill="both", expand=True)


# Clear Fields
def clear_fields():

    for entry in entries.values():
        entry.delete(0, tk.END)

    id_entry.delete(0, tk.END)


# Refresh Employee Table
def refresh_table():

    for item in tree.get_children():
        tree.delete(item)

    try:
        employees = display_employees()

        for employee in employees:
            tree.insert("", tk.END, values=employee)

    except Exception as e:
        messagebox.showerror("Database Error", str(e))


# Add Employee
def add():

    try:
        name = entries["Name"].get().strip()
        age = int(entries["Age"].get())
        department = entries["Department"].get().strip()
        salary = float(entries["Salary"].get())
        designation = entries["Designation"].get().strip()

        if not name or not department or not designation:
            messagebox.showwarning("Warning", "Please fill all fields!")
            return

        if age <= 0 or salary < 0:
            messagebox.showwarning("Warning", "Enter valid age and salary!")
            return

        add_employee(name, age, department, salary, designation)

        messagebox.showinfo("Success", "Employee added successfully!")

        clear_fields()
        refresh_table()

    except ValueError:
        messagebox.showerror("Error", "Age and Salary must be numeric!")

    except Exception as e:
        messagebox.showerror("Error", str(e))


# Remove Employee

def remove():

    try:
        employee_id = int(id_entry.get())

        if employee_id <= 0:
            messagebox.showwarning(
                "Warning",
                "Enter a valid Employee ID!"
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete Employee ID {employee_id}?"
        )

        if not confirm:
            return

        result = remove_employee(employee_id)

        if result:
            messagebox.showinfo(
                "Success",
                "Employee deleted successfully!"
            )
        else:
            messagebox.showwarning(
                "Not Found",
                "Employee ID not found!"
            )

        clear_fields()
        refresh_table()

    except ValueError:
        messagebox.showerror(
            "Error",
            "Enter a valid Employee ID!"
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))



# Promote Employee

def promote():

    try:
        employee_id = int(id_entry.get())

        new_designation = entries["Designation"].get().strip()
        salary_text = entries["Salary"].get().strip()

        if not new_designation or not salary_text:
            messagebox.showwarning(
                "Warning",
                "Enter new designation and salary!"
            )
            return

        new_salary = float(salary_text)

        if employee_id <= 0 or new_salary < 0:
            messagebox.showwarning(
                "Invalid Input",
                "Enter valid Employee ID and salary!"
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Promotion",
            f"Promote Employee ID {employee_id} to {new_designation}?"
        )

        if not confirm:
            return

        result = promote_employee(
            employee_id,
            new_designation,
            new_salary
        )

        if result:
            messagebox.showinfo(
                "Success",
                "Employee promoted successfully!"
            )
        else:
            messagebox.showwarning(
                "Not Found",
                "Employee ID not found!"
            )

        clear_fields()
        refresh_table()

    except ValueError:
        messagebox.showerror(
            "Error",
            "Enter valid Employee ID and numeric salary!"
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))


# Buttons Frame
button_frame = tk.Frame(root, bg="#f2f4f7")
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Add Employee",
    command=add,
    bg="#198754",
    fg="white",
    width=16
).grid(row=0, column=0, padx=10)

tk.Button(
    button_frame,
    text="Remove Employee",
    command=remove,
    bg="#dc3545",
    fg="white",
    width=16
).grid(row=0, column=1, padx=10)

tk.Button(
    button_frame,
    text="Promote Employee",
    command=promote,
    bg="#0d6efd",
    fg="white",
    width=16
).grid(row=0, column=2, padx=10)

tk.Button(
    button_frame,
    text="Display Employees",
    command=refresh_table,
    bg="#6c757d",
    fg="white",
    width=16
).grid(row=0, column=3, padx=10)


# Load Employees on Startup
refresh_table()

root.mainloop()
