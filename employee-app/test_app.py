from flask import Flask

print(">>> TEST_APP IS RUNNING")

app = Flask(__name__)

@app.route("/ping")
def ping():
    return "pong-test"

if __name__ == "__main__":
    app.run(debug=True)