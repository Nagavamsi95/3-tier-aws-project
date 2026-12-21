from flask import Flask, jsonify
import os
import pymysql

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to AWS Three-Tier Architecture!"

@app.route("/health")
def health():
    return jsonify(status="healthy")

@app.route("/db")
def database():
    try:
        connection = pymysql.connect(
            host=os.environ["DB_HOST"],
            user=os.environ["DB_USER"],
            password=os.environ["DB_PASSWORD"],
            database=os.environ["DB_NAME"],
            connect_timeout=5
        )
        connection.close()
        return jsonify(database="connected")
    except Exception as e:
        return jsonify(database="disconnected", error=str(e)), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
