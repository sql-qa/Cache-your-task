import json 
import sys

from datetime import datetime

data_bank = "tasks.json"

task = sys.argv[1:]

action = task[0]
do = task[1:]

print(f"{action}")
print(f"{do}")

def get():
    try:
        with open(data_bank,"r") as get_action:
            return json.load(get_action)
    except FileNotFoundError:
        return {
            "next_id": 1,
            "tasks": []
        }

def save_task(data):
    with open(data_bank,"w") as get_action:
        json.dump(data,get_action, indent=3)

if action == "add":
    data = get()

    now = datetime.now().isoformat()

    new_task = {
        "id": data["next_id"],
        "description": " ".join(do),
        "status": "todo",
        "createdAt": now,
        "updatedAt": now,
    }

    data["tasks"].append(new_task)
    data["next_id"] += 1

    save_task(data)

    print(f"Task added successfully (ID: {new_task['id']})")

elif action == "list":
    todo = get()
    if not todo.get('tasks'):
        print("Your to-do list is empty!")
    else:
        for item in todo['tasks']:
              print(f"{item['id']} -----> Status: {item['status']}   {item['description']}")