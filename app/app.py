import os
import time
import psycopg2
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

PAGE = """
<h1>Ma liste de tâches</h1>
<form method="post" action="/add">
<input name="title" placeholder="Nouvelle tâche" required>
<button>Ajouter</button>
</form>
<ul>
{% for t in tasks %}
<li>{{ t[1] }} <a href="/delete/{{ t[0] }}">[supprimer]</a></li>
{% endfor %}
</ul>
"""

def get_conn():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
    )

def run(sql, params=(), fetch=False):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(sql, params)
    rows = cur.fetchall() if fetch else None
    conn.commit()
    conn.close()
    return rows

def init_db():
    for _ in range(10):
        try:
            run("CREATE TABLE IF NOT EXISTS tasks (id SERIAL PRIMARY KEY, title TEXT NOT NULL)")
            return
        except psycopg2.OperationalError:
            time.sleep(2)
    raise RuntimeError("Base de données inaccessible")

@app.route("/")
def index():
    tasks = run("SELECT id, title FROM tasks ORDER BY id", fetch=True)
    return render_template_string(PAGE, tasks=tasks)

@app.route("/add", methods=["POST"])
def add():
    run("INSERT INTO tasks (title) VALUES (%s)", (request.form["title"],))
    return redirect("/")

@app.route("/delete/<int:task_id>")
def delete(task_id):
    run("DELETE FROM tasks WHERE id = %s", (task_id,))
    return redirect("/")

init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
