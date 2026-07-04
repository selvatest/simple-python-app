from flask import Flask
from api import register_api_routes
from ui import register_ui_routes

app = Flask(__name__)
app.secret_key = "employee-secret-key"

register_api_routes(app)
register_ui_routes(app)

if __name__ == "__main__":
    app.run(debug=True, port=5002)