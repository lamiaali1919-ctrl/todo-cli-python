import json
from pathlib import Path

FILE = Path("tasks.json")


def load_tasks():
    if FILE.exists():
        return json.loads(FILE.read_text(encoding="utf-8"))
    return []


def save_tasks(tasks):
    FILE.write_text(
        json.dumps(tasks, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def add_task(tasks, title):
    tasks.append({"title": title, "done": False})


def complete_task(tasks, number):
    tasks[number - 1]["done"] = True


def delete_task(tasks, number):
    tasks.pop(number - 1)
