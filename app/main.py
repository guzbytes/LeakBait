from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def index():
    return {
        "message": "LeakBait running",
        "db_password": os.getenv("DB_PASSWORD"),
        "aws_key": os.getenv("AWS_ACCESS_KEY_ID")
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)