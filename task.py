import json 
import sys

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
        return {}

def save_task(data):
    with open(data_bank,"w") as get_action:
        json.dump(data,get_action, indent=3)

