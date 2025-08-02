```markdown
# To-Do List App (Flask + CLI)

A simple To-Do List application with both:

- Web Interface (Flask + Bootstrap)
- Command-Line Interface (Python CLI with color output)

Tasks are stored locally in `tasks.json` (no database required).

---

## Project Structure

```
todo_flask_app/
├── app.py               # Flask web app
├── utils.py             # JSON load/save utilities
├── app_cli.py          # CLI version with color output
├── test.py          # Unit tests using pytest
├── tasks.json           # Task storage (auto-created)
├── templates/
│   └── index.html       # Bootstrap-based UI
└── README.md
```

---

## Features

### Web App (Flask)
- Add tasks with optional due dates
- View, complete, delete tasks
- Search tasks by keyword
- Sort by due date
- Clean Bootstrap UI with color-coded rows

### CLI App
- Add / list / complete / delete / search tasks
- Color-coded terminal output
- No need to start a server

---

## Run the Web App

### Install Flask
```
pip install flask
pip install termcolor
pip install pytest

```

### ▶Start App
```
For web based: python app.py

OR

For CLI based: python app_cli.py <commands>

```

### Access
[http://localhost:5000](http://localhost:5000)

---


### Example Commands
```
python todo_cli.py add "Write report" 2025-08-05
python todo_cli.py list
python todo_cli.py complete 1
python todo_cli.py delete 1
python todo_cli.py search report
```

---

### Test case Run
```
pytest test.py
```

---

## Data Storage

All tasks are saved in `tasks.json` file using JSON format.

---

## CLI Help
```
python app_cli.py

# Commands:
#   add "Task" [due]
#   list
#   complete <id>
#   delete <id>
#   search <keyword>
```

---

## Author
[charan]
```
