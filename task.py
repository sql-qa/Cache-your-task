#!/usr/bin/env python3
import json
import sys
from datetime import datetime
import redis
import os

host = os.environ.get("REDIS_HOST", "localhost")
port = int(os.environ.get("REDIS_PORT", 6379))

client = redis.Redis(host=host, port=port, socket_connect_timeout=2,decode_responses=True,)

try:
    result = client.ping()
except (redis.exceptions.ConnectionError, redis.exceptions.TimeoutError):
    print(f"Error: cannot connect to Redis at {host}:{port}")
    sys.exit(1)

data_bank = "tasks.json"
valid_statuses = ["todo", "in-progress", "done"]

task = sys.argv[1:]

if not task:
    print("Usage: task-cli <command> [arguments]")
    print("Commands: add, update, delete, mark-in-progress, mark-done, list")
    sys.exit(1)

action = task[0]
do = task[1:]


def get():
    try:
        with open(data_bank, "r") as get_action:
            return json.load(get_action)
    except FileNotFoundError:
        return {
            "next_id": 1,
            "tasks": []
        }
    except json.JSONDecodeError:
        print(f"Error: {data_bank} is corrupted or unreadable.")
        sys.exit(1)


def save_task(data):
    with open(data_bank, "w") as get_action:
        json.dump(data, get_action, indent=3)


def parse_id(value):
    try:
        return int(value)
    except ValueError:
        print(f"Error: '{value}' is not a valid task ID. IDs are numbers.")
        sys.exit(1)


if action == "add":
    if len(do) < 1:
        print('Error: add needs a description. Example: task-cli add "Buy groceries"')
        sys.exit(1)

    new_id = client.incr("next_id")
    now = datetime.now().isoformat()

    new_task = {
        "id": new_id,
        "description": " ".join(do),
        "status": "todo",
        "createdAt": now,
        "updatedAt": now,
    }

    client.hset(f"task:{new_id}", mapping=new_task)
    client.sadd("tasks",new_id)

    print(f"Task added successfully (ID: {new_id})")

elif action == "list":
    if do and do[0] not in valid_statuses:
        print(f"Invalid status '{do[0]}'. Use: todo, in-progress, or done.")
        sys.exit(1)

    redis_list = client.smembers("tasks")
    
    if not redis_list:
        print("Your to-do list is empty!")
    else:
        for item in redis_list:
            red_item = int(item)
            item = client.hgetall(f"task:{red_item}")
            if not do or item['status'] == do[0]:
                print(f"{item['id']} -----> Status: {item['status']}   {item['description']}")

elif action == "update":
    if len(do) < 2:
        print('Error: update needs an ID and a description. Example: task-cli update 1 "New text"')
        sys.exit(1)

    task_id = parse_id(do[0])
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
    if len(do) < 1:
        print("Error: delete needs a task ID. Example: task-cli delete 1")
        sys.exit(1)

    delete_id = parse_id(do[0])
    remove = get()

    deleted = False
    for d in remove['tasks']:
        if d['id'] == delete_id:
            remove['tasks'].remove(d)
            deleted = True
            break

    if deleted:
        save_task(remove)
        print(f"Task {delete_id} deleted successfully.")
    else:
        print(f"Task {delete_id} not found.")

elif action == "mark-in-progress":
    if len(do) < 1:
        print("Error: mark-in-progress needs a task ID. Example: task-cli mark-in-progress 1")
        sys.exit(1)

    status_id = parse_id(do[0])
    status_change = get()

    is_marked = False
    for update in status_change['tasks']:
        if update['id'] == status_id:
            update['status'] = 'in-progress'
            update['updatedAt'] = datetime.now().isoformat()
            is_marked = True
            break

    if is_marked:
        save_task(status_change)
        print(f"Task {status_id} marked as in-progress.")
    else:
        print(f"Task {status_id} not found.")

elif action == "mark-done":
    if len(do) < 1:
        print("Error: mark-done needs a task ID. Example: task-cli mark-done 1")
        sys.exit(1)

    status_id = parse_id(do[0])
    status_change = get()

    is_done = False
    for update in status_change['tasks']:
        if update['id'] == status_id:
            update['status'] = 'done'
            update['updatedAt'] = datetime.now().isoformat()
            is_done = True
            break

    if is_done:
        save_task(status_change)
        print(f"Task {status_id} marked as done.")
    else:
        print(f"Task {status_id} not found.")

else:
    print(f"Unknown command '{action}'.")
    print("Commands: add, update, delete, mark-in-progress, mark-done, list")
    sys.exit(1)

