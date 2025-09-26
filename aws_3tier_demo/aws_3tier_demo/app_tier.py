from flask import Flask
import pymysql
import os

app = Flask(__name__)
DB_CONFIG = {
    "host": os.environ.get("DB_HOST", "db"),
    "user": os.environ.get("DB_USER", "admin"),
    "password": os.environ.get("DB_PASSWORD", "yourpassword"),
    "database": os.environ.get("DB_NAME", "testdb")
}

@app.route('/')
def index():
    return "Hello from App Tier!"

@app.route('/db')
def db_connect():
    try:
        connection = pymysql.connect(**DB_CONFIG)
        cursor = connection.cursor()
        cursor.execute("SELECT NOW();")
        result = cursor.fetchone()
        connection.close()
        return f"Connected to DB! Current time: {result}"
    except Exception as e:
        return f"Database connection failed: {e}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
