from flask import Flask, render_template, jsonify
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("coffee.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS coffees(
        id INTEGER PRIMARY KEY,
        name TEXT,
        votes INTEGER
    )
    """)

    cur.execute("SELECT COUNT(*) FROM coffees")

    if cur.fetchone()[0] == 0:
        coffees = [
            ("Espresso",0),
            ("Cappuccino",0),
            ("Latte",0),
            ("Mocha",0)
        ]

        cur.executemany(
            "INSERT INTO coffees(name,votes) VALUES (?,?)",
            coffees
        )

    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/coffees")
def coffees():

    conn = sqlite3.connect("coffee.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM coffees")
    data = cur.fetchall()

    conn.close()

    return jsonify(data)

@app.route("/vote/<int:id>", methods=["POST"])
def vote(id):

    conn = sqlite3.connect("coffee.db")
    cur = conn.cursor()

    cur.execute(
        "UPDATE coffees SET votes=votes+1 WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return jsonify({"message":"Vote Added"})

if __name__ == "__main__":
    app.run(debug=True)