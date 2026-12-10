# Student Record Management System

A command-line Python application for managing student records with persistent JSON storage, input validation, sorting, top-scorer ranking, and formatted summary report generation.

## Project Overview

The Student Record Management System demonstrates object-oriented programming (OOP), file handling, JSON serialization, exception handling, and timestamped reporting using the Python standard library. All student records are stored in `students.json`, and summary analytics can be exported anytime to `report.txt`.

## Features

- **Add Student**: Create new student records with Roll Number, Name, Age, Department, and Marks.
- **View Students**: Display all records in a formatted table, with options to:
  - View in stored order
  - Sort by marks (highest first)
  - Sort by name (A–Z)
  - View the top 3 highest-scoring students
- **Search Student**: Look up any student by Roll Number (case-insensitive).
- **Update Student**: Modify an existing student's Name, Age, Department, or Marks while keeping unchanged fields intact.
- **Delete Student**: Remove a student record by Roll Number with a confirmation prompt.
- **Generate Summary Report**: Compute and export a timestamped `.txt` report (`report.txt`) containing:
  - Total number of students
  - Number of students per department
  - Highest-scoring student(s)
  - Top 3 highest-scoring students
  - Timestamp of report generation
- **Input Validation & Error Handling**: Prevents duplicate Roll Numbers, empty names/departments, out-of-range ages (`5`–`120`) or marks (`0`–`100`), and corrupted JSON crashes.
- **Colored Terminal Output**: Uses ANSI escape codes (and `colorama` automatically if installed) for clear visual feedback.

## Technologies Used

- **Python 3** (standard library: `json`, `datetime`, `pathlib`, `collections`, `os`, `sys`, `typing`)
- **JSON** for persistent data storage (`students.json`)
- **Plain Text** for summary reporting (`report.txt`)
- *(Optional)* `colorama` for enhanced Windows terminal color compatibility

## How to Run the Project

1. Ensure **Python 3.10+** is installed on your system.
2. Open a terminal and navigate to the project directory:

   ```bash
   cd StudentRecordSystem
   ```

3. Run the application:

   ```bash
   python main.py
   ```

4. Follow the interactive menu options (`1` through `7`).

## Folder Structure

```text
StudentRecordSystem/
├── main.py             # Interactive CLI menu, input prompts, and colored output
├── student.py          # Student class with field validation and serialization
├── student_manager.py  # StudentManager class for CRUD, JSON I/O, sorting, and reports
├── students.json       # Persistent student records (preloaded with sample data)
├── report.txt          # Generated summary report with timestamp
└── README.md           # Project documentation
```
