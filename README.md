# Student Record Management System

---

## Project Overview

The **Student Record Management System** is a menu-driven CLI application built to demonstrate Object-Oriented Programming (OOP), file handling, JSON serialization, exception handling, and timestamped reporting using Python. All student records are stored persistently in `students.json`, and summary analytics can be exported anytime to `report.txt`.

---

## Features

- **Add Student:** Register new student records with Roll Number, Name, Age, Department, and Marks, including duplicate Roll Number prevention.
- **View Students:** Display all records in a formatted table with options to view in default order, sort by Marks (High to Low), or sort by Name (A–Z).
- **Search Student:** Look up any student quickly by Roll Number (case-insensitive).
- **Update Student:** Modify an existing student's Name, Age, Department, or Marks while pressing `Enter` to keep unchanged fields intact.
- **Delete Student:** Remove a student record by Roll Number with a confirmation prompt.
- **Generate Summary Report:** Compute and export a timestamped `.txt` report (`report.txt`) containing:
  - Total number of students
  - Number of students per department
  - Highest-scoring student
  - Timestamp of report generation
- **Top 3 Leaderboard (Bonus):** View the top 3 highest-scoring students at a glance.
- **Input Validation & Error Handling:** Rejects duplicate Roll Numbers, empty inputs, numbers in names/departments, non-numeric ages (`15–100`) or marks (`0–100`), and missing/corrupted JSON files.
- **Colored Terminal Output (Bonus):** Uses ANSI escape codes for clear visual feedback with zero external dependencies.

---

## OOP & Python Concepts Used

- **Encapsulation:** Private attributes (`__roll_no`, `__name`, `__age`, `__department`, `__marks`) inside the `Student` class are protected from direct external modification and accessed/validated exclusively through explicit `get_...()` and `set_...()` methods.
- **Abstraction:** `StudentManager` hides low-level JSON parsing, file I/O, sorting, and report formatting behind clean, high-level methods (`add_student()`, `update_student()`, `generate_report()`).
- **Composition:** `StudentManager` models a *"has-a"* relationship by managing a collection of `Student` objects rather than inheriting from `Student`.
- **Polymorphism:** `Student` overrides Python's built-in `__str__()` method for clean string formatting and uses `@classmethod` (`from_dict`) as an alternative constructor for JSON deserialization.
- **File, JSON & Exception Handling:** Uses `with open(...)` context managers, `utf-8` encoding, `json.load()`, `json.dump()`, `datetime`, and `try...except` blocks (`ValueError`, `JSONDecodeError`, `OSError`) to prevent crashes.

---

## Technologies Used

| Category | Details |
| :--- | :--- |
| **Language** | Python 3.15.3 |
| **Standard Libraries** | `json`, `os`, `datetime` |
| **Data & Reporting Formats** | JSON (`students.json`) and Plain Text (`report.txt`) |
| **Version Control** | Git & GitHub |

---

## How to Run the Project

1. **Clone the repository:**

   ```bash
   git clone https://github.com/mohidjamal076/Student-Record-Management-System.git
   cd Student-Record-Management-System
   ```

2. **Ensure Python 3 is installed:**

   ```bash
   python --version
   ```

3. **Run the application:**

   ```bash
   python main.py
   ```

4. **Follow the interactive menu options (`1` through `8`).**

---

## Folder Structure

```text
StudentRecordSystem/
├── main.py             # Interactive CLI menu, input validation, and colored terminal output
├── student.py          # Student class with private attributes, getters/setters, and JSON helpers
├── student_manager.py  # StudentManager class for CRUD, JSON persistence, sorting, and reports
├── students.json       # Persistent student records (preloaded with sample data)
├── report.txt          # Generated summary report with timestamp
└── README.md           # Project documentation
```
