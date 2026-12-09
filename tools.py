import json
import os
from datetime import datetime

TASKS_FILE = "tasks.json"
NOTES_DIR = "notes"

def add_task(title: str, priority: str = "medium", deadline: str = "none") -> str:
    tasks = []
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            tasks = json.load(f)

    new_task = {
        "id": len(tasks) + 1,
        "title": title,
        "priority": priority.lower(),
        "deadline": deadline,
        "status": "pending",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    tasks.append(new_task)

    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)

    return f"Added task #{new_task['id']}: '{title}' (Priority: {priority}, Deadline: {deadline})"

def list_tasks() -> str:
    if not os.path.exists(TASKS_FILE):
        return "No tasks found yet."
    with open(TASKS_FILE, "r", encoding="utf-8") as f:
        return f.read()

def save_workflow_report(filename: str, content: str) -> str:
    os.makedirs(NOTES_DIR, exist_ok=True)
    safe_name = filename if filename.endswith(".md") else f"{filename}.md"
    filepath = os.path.join(NOTES_DIR, safe_name)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    return f"Successfully saved report to {filepath}"