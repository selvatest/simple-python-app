# Employee Management Project

This project is a modular employee management application using **Flask** for UI and API, with **MySQL** as the database backend.[1]

## Project structure

```text
project/
├── app.py
├── db.py
├── api.py
├── ui.py
└── templates/
    └── employees.html
```

## Files overview

### `app.py`
Main entry point for the Flask application. It creates the Flask app, sets the secret key, and registers UI and API routes from separate modules.[1]

### `db.py`
Contains the shared MySQL database connection logic. The API and UI modules import the connection function from this file so database access stays centralized and reusable.

### `api.py`
Contains the Flask REST API routes for employee CRUD operations such as:

- `GET /api/v1/employees`
- `GET /api/v1/employees/<id>`
- `POST /api/v1/employees`
- `PUT /api/v1/employees/<id>`
- `DELETE /api/v1/employees/<id>`

### `ui.py`
Contains the Flask UI routes. It renders the employee table page, handles form submission for adding employees, and supports deleting selected employees from the database using checkboxes in the UI.

### `templates/employees.html`
HTML template used by Flask UI. It shows:

- Employee records in a table
- Add employee form
- Checkbox-based delete option for selected rows

## Features

- MySQL-backed employee storage
- Flask-based UI for viewing and adding employees
- Bulk delete from UI using checkboxes
- Flask REST API for CRUD operations
- Modular code structure for learning and maintenance

## Application flow

1. `app.py` starts the Flask application.
2. `app.py` calls functions from `api.py` and `ui.py` to register routes.
3. `api.py` and `ui.py` call `get_db_connection()` from `db.py`.
4. Data is read from and written to the MySQL `employees` table.

## Run the app

Install required packages:

```bash
pip install flask mysql-connector-python
```

Run the Flask application:

```bash
python app.py
```

Application URLs:

- UI: `http://127.0.0.1:5002/ui`
- API: `http://127.0.0.1:5002/api/v1/employees`

## Database notes

The project expects a MySQL database with an `employees` table containing these columns:

```sql
id
first_name
last_name
email
department
```

## Learning purpose

This structure is useful for learning because it demonstrates:

- Flask UI + API in the same project
- Shared database access through a common module
- Modular project organization across multiple Python files.[1]
