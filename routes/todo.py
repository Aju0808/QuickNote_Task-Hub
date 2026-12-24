
from flask import Blueprint, render_template, request, redirect, url_for

# Create Blueprint
todo_bp = Blueprint("todo", __name__, url_prefix="/todo")

# Store tasks in memory
tasks = []

# Generate unique task IDs
next_task_id = 1


# Display all tasks
@todo_bp.route("/")
def todo_home():

    total_tasks = len(tasks)

    completed_tasks = sum(
        1 for task in tasks if task["done"]
    )

    pending_tasks = total_tasks - completed_tasks

    progress = (
        round((completed_tasks / total_tasks) * 100)
        if total_tasks > 0 else 0
    )

    return render_template(
        "todo.html",
        tasks=tasks,
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        pending_tasks=pending_tasks,
        progress=progress
    )

# Add a new task
@todo_bp.route("/add", methods=["POST"])
def add_task():
    global next_task_id

    task_name = request.form.get("task", "").strip()

    if task_name:
        tasks.append({
            "id": next_task_id,
            "name": task_name,
            "done": False
        })

        next_task_id += 1

    return redirect(url_for("todo.todo_home"))


# Mark task as completed or undo
@todo_bp.route("/complete/<int:task_id>", methods=["POST"])
def complete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = not task["done"]
            break

    return redirect(url_for("todo.todo_home"))


# Delete a task
@todo_bp.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    tasks[:] = [
        task for task in tasks
        if task["id"] != task_id
    ]

    return redirect(url_for("todo.todo_home"))
