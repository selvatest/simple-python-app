import mysql.connector

db_config = {
    "host": "172.17.5.177",
    "user": "workbench",
    "password": "Workbench123!",
    "database": "employee_db"
}

def get_db_connection():
    return mysql.connector.connect(
        host=db_config["host"],
        user=db_config["user"],
        password=db_config["password"],
        database=db_config["database"]
    )