# Finance Tracker (Python OOP Project)

A simple Finance Tracker built with **Python OOP** concepts.  
This project lets you:
- Add income and expense transactions
- View all transactions
- Calculate your current balance
- Save and load data from JSON

## 🛠 Tech Used
- Python 3
- OOP (Classes & Objects)
- File I/O (JSON)

## 📂 Project Structure
- models.py → Transaction class
- tracker.py → FinanceTracker class (core logic)
- utils.py → Helper functions
- finance_tracker.py → Entry point
- data/finance_data.json → Data storage

## 🚀 How to Run
bash
python finance_tracker.py
# Task Manager - Mini Trello

A **console-based Task Management App** built with **Python and OOP principles**.  
Manage your tasks efficiently, track deadlines, set priorities, and filter tasks.  
This project demonstrates **object-oriented design, persistence, and robust input handling**.

---

## Features

- ✅ Add tasks with **title, description, priority (Low/Medium/High), and deadline**.
- ✅ **Mark tasks as Done or Pending**.
- ✅ **Delete tasks** safely by Task ID.
- ✅ **Filter tasks** by priority or status.
- ✅ **Persistent storage**: tasks saved in `storage.json`.
- ✅ **Multiple users** support, each with their own task board.
- ✅ **Safe input handling** — program never crashes due to invalid input.
- ✅ **Professional OOP structure**:
  - `Task` – represents a single task.
  - `User` – manages user tasks.
  - `TaskManager` – handles all users, tasks, and storage.
- ✅ **UUID-based unique Task IDs** (shortened for console display).
- ✅ Scalable design for future extensions: CLI → GUI → Web API.

---

## Installation

1. **Clone the repository**
bash
git clone https://github.com/YOUR_USERNAME/task-manager.git
cd task-manager
