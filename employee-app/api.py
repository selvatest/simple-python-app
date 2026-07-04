from flask import jsonify, request
from db import get_db_connection

BASE_URL = "/api/v1/employees"

def register_api_routes(app):

    @app.route(BASE_URL, methods=["GET"])
    def get_employees():
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT id, first_name, last_name, email, department FROM employees")
        employees = cursor.fetchall()

        cursor.close()
        conn.close()

        return jsonify(employees), 200

    @app.route(f"{BASE_URL}/<int:employee_id>", methods=["GET"])
    def get_employee(employee_id):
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
            return jsonify({"error": "Employee not found"}), 404

        return jsonify(employee), 200

    @app.route(BASE_URL, methods=["POST"])
    def add_employee():
        data = request.get_json()

        required_fields = ["first_name", "last_name", "email", "department"]
        if not data or not all(field in data for field in required_fields):
            return jsonify({"error": "Missing required fields"}), 400

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("""
            INSERT INTO employees (first_name, last_name, email, department)
            VALUES (%s, %s, %s, %s)
        """, (
            data["first_name"],
            data["last_name"],
            data["email"],
            data["department"]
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

        return jsonify(new_employee), 201

    @app.route(f"{BASE_URL}/<int:employee_id>", methods=["PUT"])
    def update_employee(employee_id):
        data = request.get_json()
        if not data:
            return jsonify({"error": "No input data provided"}), 400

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
            return jsonify({"error": "Employee not found"}), 404

        first_name = data.get("first_name", existing["first_name"])
        last_name = data.get("last_name", existing["last_name"])
        email = data.get("email", existing["email"])
        department = data.get("department", existing["department"])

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

        return jsonify(updated), 200

    @app.route(f"{BASE_URL}/<int:employee_id>", methods=["DELETE"])
    def delete_employee(employee_id):
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("DELETE FROM employees WHERE id = %s", (employee_id,))
        conn.commit()

        if cursor.rowcount == 0:
            cursor.close()
            conn.close()
            return jsonify({"error": "Employee not found"}), 404

        cursor.close()
        conn.close()

        return jsonify({"message": "Employee deleted successfully"}), 200