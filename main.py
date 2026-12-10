import os
from student import Student
from student_manager import StudentManager

# Enable ANSI escape colors on Windows terminals
os.system("")


class Colors:
    HEADER = "\033[95m"
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    BOLD = "\033[1m"
    RESET = "\033[0m"


def print_success(msg):
    print(f"{Colors.GREEN}{msg}{Colors.RESET}")


def print_error(msg):
    print(f"{Colors.RED}{msg}{Colors.RESET}")


def print_info(msg):
    print(f"{Colors.CYAN}{msg}{Colors.RESET}")


def get_non_empty_input(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print_error("Input cannot be empty. Please try again.")


def get_valid_text(prompt, allow_blank=False):
    while True:
        value = input(prompt).strip()
        if allow_blank and value == "":
            return None
        if not value:
            print_error("Input cannot be empty. Please try again.")
            continue
        if not value.replace(" ", "").isalpha():
            print_error("Invalid input. Only letters and spaces are allowed (no numbers).")
            continue
        return " ".join(value.split())


def get_valid_age(prompt, allow_blank=False):
    while True:
        raw = input(prompt).strip()
        if allow_blank and raw == "":
            return None
        if not raw.isdigit():
            print_error("Invalid input. Age must be digits only (no letters or decimals).")
            continue
        age = int(raw)
        if 15 <= age <= 100:
            return age
        print_error("Age must be between 15 and 100.")


def get_valid_marks(prompt, allow_blank=False):
    while True:
        raw = input(prompt).strip()
        if allow_blank and raw == "":
            return None
        try:
            marks = float(raw)
            if 15.0 <= marks <= 100.0:
                return marks
            print_error("Marks must be between 15 and 100.")
        except ValueError:
            print_error("Invalid input. Please enter a numeric value for marks.")


def display_table(students):
    if not students:
        print_info("No student records found.")
        return

    print(f"\n{Colors.BOLD}{'-' * 76}")
    print(f"{'Roll No':<12} | {'Name':<20} | {'Age':<5} | {'Department':<15} | {'Marks':<8}")
    print(f"{'-' * 76}{Colors.RESET}")
    for s in students:
        print(
            f"{s.get_roll_no():<12} | "
            f"{s.get_name():<20} | "
            f"{s.get_age():<5} | "
            f"{s.get_department():<15} | "
            f"{s.get_marks():<8.2f}"
        )
    print(f"{'-' * 76}\n")


def main():
    manager = StudentManager()

    while True:
        print(f"\n{Colors.HEADER}{Colors.BOLD}=== Student Record Management System ==={Colors.RESET}")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Generate Report")
        print("7. View Top 3 Students (Bonus)")
        print("8. Exit")

        choice = input(f"\n{Colors.YELLOW}Enter your choice (1-8): {Colors.RESET}").strip()

        if choice == "1":
            print_info("\n--- Add New Student ---")
            roll_no = get_non_empty_input("Enter Roll Number: ")
            if manager.search_student(roll_no) is not None:
                print_error(f"Student with Roll Number '{roll_no}' already exists!")
                continue

            name = get_valid_text("Enter Name: ")
            age = get_valid_age("Enter Age: ")
            department = get_valid_text("Enter Department: ")
            marks = get_valid_marks("Enter Marks (0-100): ")

            try:
                new_student = Student(roll_no, name, age, department, marks)
                if manager.add_student(new_student):
                    print_success("Student record added successfully!")
            except ValueError as error:
                print_error(f"Error: {error}")

        elif choice == "2":
            print_info("\n--- View Students ---")
            print("Sort by: [1] Default Order  [2] Marks (High to Low)  [3] Name (A-Z)")
            sort_choice = input("Choose option (default 1): ").strip()
            sort_map = {"2": "marks", "3": "name"}
            students = manager.get_all_students(sort_by=sort_map.get(sort_choice))
            display_table(students)

        elif choice == "3":
            print_info("\n--- Search Student ---")
            roll_no = get_non_empty_input("Enter Roll Number to search: ")
            student = manager.search_student(roll_no)
            if student is not None:
                display_table([student])
            else:
                print_error(f"No student found with Roll Number '{roll_no}'.")

        elif choice == "4":
            print_info("\n--- Update Student ---")
            roll_no = get_non_empty_input("Enter Roll Number to update: ")
            existing = manager.search_student(roll_no)
            if existing is None:
                print_error(f"No student found with Roll Number '{roll_no}'.")
                continue

            print_info(f"Current Record -> {existing}")
            print("Press Enter to keep the existing value.")
            name = get_valid_text(f"New Name [{existing.get_name()}]: ", allow_blank=True)
            age = get_valid_age(f"New Age [{existing.get_age()}]: ", allow_blank=True)
            department = get_valid_text(f"New Department [{existing.get_department()}]: ", allow_blank=True)
            marks = get_valid_marks(f"New Marks [{existing.get_marks()}]: ", allow_blank=True)

            try:
                if manager.update_student(roll_no, name, age, department, marks):
                    print_success("Student record updated successfully!")
            except ValueError as error:
                print_error(f"Error: {error}")

        elif choice == "5":
            print_info("\n--- Delete Student ---")
            roll_no = get_non_empty_input("Enter Roll Number to delete: ")
            student = manager.search_student(roll_no)
            if student is None:
                print_error(f"No student found with Roll Number '{roll_no}'.")
                continue

            confirm = input(f"Are you sure you want to delete {student.get_name()}? (y/n): ").strip().lower()
            if confirm == "y":
                manager.delete_student(roll_no)
                print_success("Student record deleted successfully!")
            else:
                print_info("Deletion cancelled.")

        elif choice == "6":
            print_info("\n--- Summary Report ---")
            report = manager.generate_report()
            print(report)
            print_success("Report saved to 'report.txt'.")

        elif choice == "7":
            print_info("\n--- Top 3 Highest-Scoring Students ---")
            top_students = manager.get_top_students(3)
            display_table(top_students)

        elif choice == "8":
            print_success("Exiting Student Record Management System. Goodbye!")
            break

        else:
            print_error("Invalid choice. Please select an option between 1 and 8.")


if __name__ == "__main__":
    main()
