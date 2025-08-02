import json, os, sys
from termcolor import colored

TASK_FILE = 'tasks.json'

def load_tasks():
    return json.load(open(TASK_FILE)) if os.path.exists(TASK_FILE) else []

def save_tasks(tasks):
    with open(TASK_FILE, 'w') as f:
        json.dump(tasks, f, indent=2)

def list_tasks():
    for t in sorted(load_tasks(), key=lambda x: x.get('due', '')):
        print(f"[{t['id']}] {t['description']} | Due: {t.get('due', '-')} | Status: " + (
            colored('✓ Completed', 'green') if t['completed'] else colored('✗ Pending', 'yellow')))

def add_task(desc, due=None):
    tasks = load_tasks()
    new_task = {'id': max([t['id'] for t in tasks], default=0)+1, 'description': desc, 'completed': False, 'due': due}
    tasks.append(new_task); save_tasks(tasks); print(colored("Task added!", "cyan"))

def complete_task(task_id):
    tasks = load_tasks()
    for t in tasks:
        if t['id'] == task_id:
            t['completed'] = True; save_tasks(tasks); print(colored("Task completed!", "green")); return
    print(colored("Task not found", "red"))

def delete_task(task_id):
    tasks = [t for t in load_tasks() if t['id'] != task_id]
    save_tasks(tasks); print(colored("Task deleted", "red"))

def search_tasks(keyword):
    for t in load_tasks():
        if keyword.lower() in t['description'].lower():
            print(f"[{t['id']}] {t['description']} | Due: {t.get('due', '-')} | Status: " + (
                colored('✓ Completed', 'green') if t['completed'] else colored('✗ Pending', 'yellow')))

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else None
    if cmd == 'add': add_task(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    elif cmd == 'list': list_tasks()
    elif cmd == 'complete': complete_task(int(sys.argv[2]))
    elif cmd == 'delete': delete_task(int(sys.argv[2]))
    elif cmd == 'search': search_tasks(sys.argv[2])
    else: print("Commands: add, list, complete, delete, search")
