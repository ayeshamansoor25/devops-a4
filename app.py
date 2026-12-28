import os
import time

import pymysql
from flask import Flask

app = Flask(__name__)


def db():
    return pymysql.connect(host="db", user="root", password=os.environ["DB_PASSWORD"],
                           database="appdb", autocommit=True)


@app.route("/")
def home():
    with open("RESPONSE_DELAY") as f:
        time.sleep(float(f.read().strip()))
    con = db()
    with con, con.cursor() as c:
        c.execute("CREATE TABLE IF NOT EXISTS visits (id INT AUTO_INCREMENT PRIMARY KEY)")
        c.execute("INSERT INTO visits VALUES ()")
        c.execute("SELECT COUNT(*) FROM visits")
        return f"Visits: {c.fetchone()[0]}"


@app.route("/health")
def health():
    return "ok"
