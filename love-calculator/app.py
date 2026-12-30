from flask import Flask, render_template_string, request
import sqlite3
import os
import random

app = Flask(__name__)

DATABASE = "/app/data/love_calculator.db"

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Love Calculator</title>
    <style>
        body {
            font-family: Arial;
            background: #fff0f5;
            text-align: center;
            padding: 50px;
        }
        .container {
            background: white;
            padding: 30px;
            border-radius: 15px;
            max-width: 400px;
            margin: auto;
        }
        input, button {
            padding: 12px;
            margin: 10px;
            width: 85%;
        }
        button {
            background: #e91e63;
            color: white;
            border: none;
            cursor: pointer;
        }
        h1 { color: #e91e63; }
    </style>
</head>
<body>
    <div class="container">
        <h1>❤️ Love Calculator</h1>

        <form method="POST">
            <input name="name1" placeholder="Your name" required>
            <input name="name2" placeholder="Partner's name" required>
            <button type="submit">Calculate Love</button>
        </form>

        {% if result is not none %}
            <h2>{{ result }}% ❤️</h2>
            <p>{{ name1 }} and {{ name2 }}</p>
        {% endif %}
    </div>
</body>
</html>
"""


def init_database():
    os.makedirs(os.path.dirname(DATABASE), exist_ok=True)

    with sqlite3.connect(DATABASE) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS calculations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name1 TEXT NOT NULL,
                name2 TEXT NOT NULL,
                percentage INTEGER NOT NULL
            )
        """)


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    name1 = ""
    name2 = ""

    if request.method == "POST":
        name1 = request.form["name1"]
        name2 = request.form["name2"]
        result = random.randint(50, 100)

        with sqlite3.connect(DATABASE) as conn:
            conn.execute(
                "INSERT INTO calculations "
                "(name1, name2, percentage) VALUES (?, ?, ?)",
                (name1, name2, result)
            )

    return render_template_string(
        HTML,
        result=result,
        name1=name1,
        name2=name2
    )


init_database()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
