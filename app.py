
from flask import Flask, render_template, request, redirect
import json
import os

app = Flask(__name__)
FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(FILE):
        return []

    with open(FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_tasks(tasks):
    with open(FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)


@app.route("/")
def home():
    tasks = load_tasks()
    completed = sum(1 for task in tasks if task["done"])

    return render_template(
        "index.html",
        tasks=tasks,
        completed=completed,
        total=len(tasks)
    )


@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title", "").strip()

    if title:
        tasks = load_tasks()
        tasks.append({"title": title, "done": False})
        save_tasks(tasks)

    return redirect("/")


@app.route("/complete/<int:task_id>")
def complete(task_id):
    tasks = load_tasks()

    if 0 <= task_id < len(tasks):
        tasks[task_id]["done"] = not tasks[task_id]["done"]
        save_tasks(tasks)

    return redirect("/")


@app.route("/delete/<int:task_id>")
def delete(task_id):
    tasks = load_tasks()

    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
        save_tasks(tasks)

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
