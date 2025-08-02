import json
import os

def load_tasks(filepath):
    if not os.path.exists(filepath):
        return []
    with open(filepath, 'r') as f:
        return json.load(f)

def save_tasks(filepath, tasks):
    with open(filepath, 'w') as f:
        json.dump(tasks, f, indent=2)

def generate_id(tasks):
    return max([t['id'] for t in tasks], default=0) + 1
