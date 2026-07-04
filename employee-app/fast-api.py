from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from db import get_db_connection

app = FastAPI(title="Employee FastAPI Service")


class EmployeeCreate(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    department: str


class EmployeeUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    email: EmailStr | None = None
    department: str | None = None


@app.get("/api/v1/employees")
def get_employees():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT id, first_name, last_name, email, department FROM employees")
    employees = cursor.fetchall()

    cursor.close()
    conn.close()

    return employees


@app.get("/api/v1/employees/{employee_id}")
def get_employee(employee_id: int):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT id, first_name, last_name, email, department FROM employees WHERE id = %s",
        (employee_id,)
    )
    employee = cursor.fetchone()

    cursor.close()
    conn.close()

    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    return employee


@app.post("/api/v1/employees")
def add_employee(employee: EmployeeCreate):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        INSERT INTO employees (first_name, last_name, email, department)
        VALUES (%s, %s, %s, %s)
    """, (
        employee.first_name,
        employee.last_name,
        employee.email,
        employee.department
    ))
    conn.commit()

    new_id = cursor.lastrowid

    cursor.execute(
        "SELECT id, first_name, last_name, email, department FROM employees WHERE id = %s",
        (new_id,)
    )
    new_employee = cursor.fetchone()

    cursor.close()
    conn.close()

    return new_employee


@app.put("/api/v1/employees/{employee_id}")
def update_employee(employee_id: int, employee: EmployeeUpdate):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT id, first_name, last_name, email, department FROM employees WHERE id = %s",
        (employee_id,)
    )
    existing = cursor.fetchone()

    if not existing:
        cursor.close()
        conn.close()
        raise HTTPException(status_code=404, detail="Employee not found")

    first_name = employee.first_name if employee.first_name is not None else existing["first_name"]
    last_name = employee.last_name if employee.last_name is not None else existing["last_name"]
    email = employee.email if employee.email is not None else existing["email"]
    department = employee.department if employee.department is not None else existing["department"]

    cursor.execute("""
        UPDATE employees
        SET first_name = %s, last_name = %s, email = %s, department = %s
        WHERE id = %s
    """, (first_name, last_name, email, department, employee_id))
    conn.commit()

    cursor.execute(
        "SELECT id, first_name, last_name, email, department FROM employees WHERE id = %s",
        (employee_id,)
    )
    updated = cursor.fetchone()

    cursor.close()
    conn.close()

    return updated


@app.delete("/api/v1/employees/{employee_id}")
def delete_employee(employee_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM employees WHERE id = %s", (employee_id,))
    conn.commit()

    deleted = cursor.rowcount

    cursor.close()
    conn.close()

    if deleted == 0:
        raise HTTPException(status_code=404, detail="Employee not found")

    return {"message": "Employee deleted successfully"}