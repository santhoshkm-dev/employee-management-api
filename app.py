from flask import Flask, request
import sqlite3

app = Flask(__name__)


def get_connection():
    return sqlite3.connect("employee.db")


def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        role TEXT,
        salary INTEGER
    )
    """)

    conn.commit()
    conn.close()


create_table()


@app.route("/")
def home():
    return {
        "message": "Employee API Running"
    }


# CREATE
@app.route("/employee", methods=["POST"])
def add_employee():

    data = request.get_json()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO employees(name, role, salary)
        VALUES (?, ?, ?)
        """,
        (data["name"], data["role"], data["salary"])
    )

    conn.commit()
    conn.close()

    return {
        "message": "Employee Added Successfully"
    }


# READ ALL
@app.route("/employees")
def get_all_employees():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees")

    rows = cursor.fetchall()

    conn.close()

    employees = []

    for row in rows:
        employees.append({
            "id": row[0],
            "name": row[1],
            "role": row[2],
            "salary": row[3]
        })

    return employees


# READ ONE
@app.route("/employee/<int:id>")
def get_employee(id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM employees WHERE id=?",
        (id,)
    )

    employee = cursor.fetchone()

    conn.close()

    if employee:
        return {
            "id": employee[0],
            "name": employee[1],
            "role": employee[2],
            "salary": employee[3]
        }

    return {
        "message": "Employee Not Found"
    }


# UPDATE
@app.route("/employee/<int:id>", methods=["PUT"])
def update_employee(id):

    data = request.get_json()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE employees
        SET salary = ?
        WHERE id = ?
        """,
        (data["salary"], id)
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return {
            "message": "Employee Not Found"
        }

    conn.close()

    return {
        "message": "Employee Updated Successfully"
    }


# DELETE
@app.route("/employee/<int:id>", methods=["DELETE"])
def delete_employee(id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM employees WHERE id=?",
        (id,)
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return {
            "message": "Employee Not Found"
        }

    conn.close()

    return {
        "message": "Employee Deleted Successfully"
    }


if __name__ == "__main__":
    app.run(debug=True)