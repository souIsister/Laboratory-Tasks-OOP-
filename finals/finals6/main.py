import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=""
)

cursor = conn.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS testdb")
conn.database = "testdb"

cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        emp_id INT PRIMARY KEY,
        name VARCHAR(255),
        salary FLOAT
    )
""")

def add_employee():
    name = input("Enter name: ")
    emp_id = input("Enter employee ID: ")
    salary = float(input("Enter salary: "))
    cursor.execute("INSERT INTO employees (emp_id, name, salary) VALUES (%s, %s, %s)",
                   (emp_id, name, salary))
    conn.commit()
    print("Employee added successfully!\n")
    view_employees()


def view_employees():
    cursor.execute("SELECT * FROM employees")
    rows = cursor.fetchall()
    if rows:
        print("\nEmployees List:")
        for row in rows:
            print(row)
    else:
        print("\nNo employees found.")

def update_employee():
    emp_id = input("Enter employee ID to update: ")
    name = input("Enter new name: ")
    salary = float(input("Enter new salary: "))
    cursor.execute("UPDATE employees SET name=%s, salary=%s WHERE emp_id=%s",
                   (name, salary, emp_id))
    conn.commit()
    print("Employee updated successfully!\n")


def delete_employee():
    emp_id = input("Enter employee ID to delete: ")
    cursor.execute("DELETE FROM employees WHERE emp_id=%s", (emp_id,))
    conn.commit()
    print("Employee deleted successfully!\n")

def search_employee():
    print("Search by:")
    print("1. Name")
    print("2. Employee ID")
    choice = input("Enter your choice: ")
    if choice == "1":
        name = input("Enter name to search: ")
        cursor.execute("SELECT * FROM employees WHERE name LIKE %s", ('%' + name + '%',))
    elif choice == "2":
        emp_id = input("Enter employee ID to search: ")
        cursor.execute("SELECT * FROM employees WHERE emp_id = %s", (emp_id,))
    else:
        print("Invalid choice.")
        return
    rows = cursor.fetchall()
    if rows:
        print("\nSearch Results:")
        for row in rows:
            print(row)
    else:
        print("\nNo employees found.")


def main():
    while True:
        print()
        print("------ EMPLOYEE MANAGER ------")
        print("Choose an action:")
        print("1 - Add Employee")
        print("2 - View Employees")
        print("3 - Update Employee")
        print("4 - Delete Employee")
        print("5 - Search Employee")
        print("0 - Exit")

        choice = input("\nSelect an option (1-5): ")
        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            update_employee()
        elif choice == "4":
            delete_employee()
        elif choice == "5":
            search_employee()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
