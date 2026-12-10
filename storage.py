import json
from task import Task
def save_tasks(tasks):
    data = []
    for task in tasks:
        data.append({
            "id": task.id,
            "title": task.title,
            "status": task.status,
            "priority":task.priority,
            "due date":task.due_date
        })

    with open("tasks.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

def load_tasks():
    tasks = []
    try:
        with open("tasks.json", "r", encoding="utf-8") as file:
            data = json.load(file)
        for item in data:
            task = Task(
    item["id"],
    item["title"],
    item["status"],
    item["priority"],
    item["due_date"],
)
            tasks.append(task)
        return tasks
    except FileNotFoundError:
        return []
    except (json.JSONDecodeError, KeyError, TypeError):
        print("Error! Invalid or corrupted tasks.json file.")
        return []
