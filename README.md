# 📝 Task Tracker CLI

A simple Command-Line Task Tracker built with Python.

This project allows users to manage their daily tasks directly from the terminal. All tasks are stored in a JSON file, so they remain available after closing the program.

---

## ✨ Features

- ✅ Add new tasks
- 📋 Show all tasks
- 🔄 Update task status
- 💾 Save tasks to a JSON file
- 📅 Automatically store creation date
- 🕒 Automatically store last update time
- ⚠️ Input validation
- 🛡️ Error handling for missing or corrupted JSON files

---

## 📂 Project Structure

```
task_tracker/
│
├── todo.py          # Main application
├── data.json        # Task database
└── README.md
```

---

## 🚀 Getting Started

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/task_tracker.git
```

### Go to the project folder

```bash
cd task_tracker
```

### Run the project

```bash
python todo.py
```

---

## 📖 Menu

```
1) Add Task
2) Show Tasks
3) Remove Task
4) Change Status
5) Exit
```

---

## 📌 Task Format

Each task is stored like this:

```json
{
  "task": "Learn Python",
  "priority": "high",
  "created_at": "2026-06-26 18:30",
  "updated_at": "2026-06-26 20:15",
  "status": "Done"
}
```

---

## 🛠️ Technologies Used

- Python 3
- JSON
- datetime module

---

## 📚 What I Learned

This project helped me practice:

- Functions
- Lists & Dictionaries
- JSON File Handling
- Exception Handling
- Loops
- Conditional Statements
- Working with Dates and Times

---

## 🔮 Future Improvements

- Search tasks
- Edit tasks
- Sort by priority
- Sort by date
- Filter completed tasks
- Colored terminal output
- Task IDs
- Due dates
- Unit tests

---

## 👨‍💻 Author

**Mohammadreza**

This project was built as part of my Python learning journey.
