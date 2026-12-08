import json 
import sys

from datetime import datetime

data_bank = "tasks.json"

task = sys.argv[1:]

action = task[0]
do = task[1:]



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
            if not do or item['status'] == do[0]:
                print(f"{item['id']} -----> Status: {item['status']}   {item['description']}")
                             
        

elif action == "update":
    task_id = int(do[0])
    new_description = " ".join(do[1:])
    find = get()

    found = False
    for finds in find['tasks']:
        if finds['id'] == task_id:
            finds['description'] = new_description
            finds['updatedAt'] = datetime.now().isoformat()
            found = True
            break

    if found:
        save_task(find)
        print(f"Task {task_id} updated successfully.")
    else:
        print(f"Task {task_id} not found.")

elif action == "delete":
    remove = get()
    delete_id = int(do[0])

    deleted = False
    for d in remove['tasks']:
        if d['id'] == delete_id:
            remove['tasks'].remove(d)
            deleted = True
            break
            
    if deleted:
        save_task(remove)

        print(f"Task {delete_id} deleted succesfully.")
    else:
        print(f"Task {delete_id} not found.")

elif action == "mark-done":
    status_change = get()
    status_id = int(do[0])

    is_done = False
    for update in status_change['tasks']:
        if update['id'] == status_id:
            update['status'] = 'done'
            is_done = True
            break
    if is_done:
        save_task(status_change)
        print(f"Task {status_id} marked as done.")
    else:
        print(f"Task {status_id} not found.")