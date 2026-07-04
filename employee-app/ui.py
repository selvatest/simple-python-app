from flask import render_template, request, redirect, url_for, flash
from db import get_db_connection

def register_ui_routes(app):

    @app.route("/")
    def home():
        return redirect(url_for("employee_ui"))

    @app.route("/ui", methods=["GET", "POST"])
    def employee_ui():
        if request.method == "POST":
            first_name = request.form.get("first_name")
            last_name = request.form.get("last_name")
            email = request.form.get("email")
            department = request.form.get("department")

            if not all([first_name, last_name, email, department]):
                flash("All fields are required.", "error")
                return redirect(url_for("employee_ui"))

            conn = get_db_connection()
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO employees (first_name, last_name, email, department)
                VALUES (%s, %s, %s, %s)
            """, (first_name, last_name, email, department))
            conn.commit()

            cursor.close()
            conn.close()

            flash("Employee added successfully.", "success")
            return redirect(url_for("employee_ui"))

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, first_name, last_name, email, department FROM employees ORDER BY id DESC")
        employees = cursor.fetchall()
        cursor.close()
        conn.close()

        return render_template("employees.html", employees=employees)

    @app.route("/ui/delete", methods=["POST"])
    def delete_selected_employees():
        selected_ids = request.form.getlist("selected_ids")

        if not selected_ids:
            flash("Please select at least one employee to delete.", "error")
            return redirect(url_for("employee_ui"))

        conn = get_db_connection()
        cursor = conn.cursor()

        placeholders = ", ".join(["%s"] * len(selected_ids))
        query = f"DELETE FROM employees WHERE id IN ({placeholders})"
        cursor.execute(query, selected_ids)
        conn.commit()

        deleted_count = cursor.rowcount

        cursor.close()
        conn.close()

        flash(f"{deleted_count} employee(s) deleted successfully.", "success")
        return redirect(url_for("employee_ui"))