"""Main menu for the Student Record and Academic Management System."""
from student_functions import (
    add_student, find_student, update_student, delete_student,
    calculate_average, calculate_grade, generate_report
)
from file_handler import load_data, save_data


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid whole number.")


def read_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def read_marks():
    marks = []
    for subject in ["Python", "Mathematics", "English"]:
        while True:
            mark = read_float(f"Enter {subject} marks (0-100): ")
            if 0 <= mark <= 100:
                marks.append(mark)
                break
            print("Marks must be between 0 and 100.")
    return marks


def display_students(students):
    if not students:
        print("No student records available.")
        return
    print("\nROLL NO | NAME | AVERAGE | GRADE | ATTENDANCE")
    print("-" * 55)
    for student in sorted(students, key=lambda item: item["roll_no"]):
        average = calculate_average(student["marks"])
        grade = calculate_grade(average)
        print(f'{student["roll_no"]} | {student["name"]} | {average:.2f} | '
              f'{grade} | {student["attendance"]}%')


def main():
    try:
        students = load_data()
    except (OSError, ValueError) as error:
        print(f"Could not load data: {error}")
        students = []

    while True:
        print("\n===== STUDENT RECORD MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Generate Student Report")
        print("7. Save Data")
        print("8. Exit")
        choice = input("Enter your choice (1-8): ").strip()

        try:
            if choice == "1":
                roll_no = read_int("Enter roll number: ")
                name = input("Enter student name: ").strip()
                if not name:
                    print("Name cannot be empty.")
                    continue
                marks = read_marks()
                attendance = read_float("Enter attendance percentage (0-100): ")
                add_student(students, roll_no, name, marks, attendance)
                save_data(students)
                print("Student added and saved successfully.")

            elif choice == "2":
                display_students(students)

            elif choice == "3":
                roll_no = read_int("Enter roll number to search: ")
                student = find_student(students, roll_no)
                if student:
                    print(generate_report(student))
                else:
                    print("Student record not found.")

            elif choice == "4":
                roll_no = read_int("Enter roll number to update: ")
                student = find_student(students, roll_no)
                if not student:
                    print("Student record not found.")
                    continue
                print("Press Enter to keep the current value.")
                name_input = input(f'Name [{student["name"]}]: ').strip()
                marks_input = input("Update all 3 marks? (y/n): ").strip().lower()
                new_marks = read_marks() if marks_input == "y" else None
                attendance_input = input(
                    f'Attendance [{student["attendance"]}] (blank to keep): '
                ).strip()
                new_attendance = float(attendance_input) if attendance_input else None
                update_student(students, roll_no, name_input or None,
                               new_marks, new_attendance)
                save_data(students)
                print("Student updated successfully.")

            elif choice == "5":
                roll_no = read_int("Enter roll number to delete: ")
                delete_student(students, roll_no)
                save_data(students)
                print("Student deleted successfully.")

            elif choice == "6":
                roll_no = read_int("Enter roll number for report: ")
                student = find_student(students, roll_no)
                if student:
                    report = generate_report(student)
                    print(report)
                    reports_dir = __import__("pathlib").Path(__file__).resolve().parent.parent / "reports"
                    reports_dir.mkdir(exist_ok=True)
                    report_path = reports_dir / f"report_{roll_no}.txt"
                    report_path.write_text(report, encoding="utf-8")
                    print(f"Report saved to: {report_path}")
                else:
                    print("Student record not found.")

            elif choice == "7":
                save_data(students)
                print("All records saved successfully.")

            elif choice == "8":
                save_data(students)
                print("Data saved. Thank you!")
                break

            else:
                print("Invalid menu choice. Please select 1 to 8.")

        except (ValueError, LookupError, OSError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
