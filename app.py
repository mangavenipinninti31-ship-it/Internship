from flask import Flask
from dotenv import load_dotenv
import psycopg
import os

load_dotenv()

app = Flask(__name__)

def get_db_connection():
    connection = psycopg.connect(
        host=os.getenv('DB_HOST'),
        dbname=os.getenv('DB_NAME'),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        port=os.getenv('DB_PORT')
    )
    return connection

@app.route('/')
def home():
    conn = get_db_connection()
    conn.close()
    return "Flask + Postgres Connected!"

if __name__ == "__main__":
    app.run(debug=True)