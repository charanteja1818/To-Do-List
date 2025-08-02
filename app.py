from flask import Flask, render_template, request, redirect
from utils import load_tasks, save_tasks, generate_id
from datetime import datetime

app = Flask(__name__)
TASKS_FILE = "tasks.json"

@app.route('/')
def home():
    tasks = load_tasks(TASKS_FILE)
    keyword = request.args.get('search')
    if keyword:
        tasks = [t for t in tasks if keyword.lower() in t['description'].lower()]
    tasks = sorted(tasks, key=lambda x: x.get('due', ''))
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    desc = request.form.get('description')
    due = request.form.get('due')
    tasks = load_tasks(TASKS_FILE)
    task = {
        'id': generate_id(tasks),
        'description': desc,
        'completed': False,
        'due': due
    }
    tasks.append(task)
    save_tasks(TASKS_FILE, tasks)
    return redirect('/')

@app.route('/complete/<int:task_id>', methods=['POST'])
def complete_task(task_id):
    tasks = load_tasks(TASKS_FILE)
    for task in tasks:
        if task['id'] == task_id:
            task['completed'] = True
            break
    save_tasks(TASKS_FILE, tasks)
    return redirect('/')

@app.route('/delete/<int:task_id>', methods=['POST'])
def delete_task(task_id):
    tasks = load_tasks(TASKS_FILE)
    tasks = [t for t in tasks if t['id'] != task_id]
    save_tasks(TASKS_FILE, tasks)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
