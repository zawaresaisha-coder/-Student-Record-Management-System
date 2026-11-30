"""Reusable functions for the Student Record Management System."""

def find_student(students, roll_no):
    """Return a student dictionary by roll number, or None if not found."""
    for student in students:
        if student["roll_no"] == roll_no:
            return student
    return None


def calculate_average(marks):
    """Calculate average marks from a list of numeric marks."""
    if not marks:
        return 0.0
    return sum(marks) / len(marks)


def calculate_grade(average):
    """Return a simple grade based on average marks."""
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def add_student(students, roll_no, name, marks, attendance):
    """Add a student after validating unique roll number and input ranges."""
    if find_student(students, roll_no):
        raise ValueError("A student with this roll number already exists.")
    if len(marks) != 3 or any(mark < 0 or mark > 100 for mark in marks):
        raise ValueError("Enter exactly three marks between 0 and 100.")
    if attendance < 0 or attendance > 100:
        raise ValueError("Attendance must be between 0 and 100.")

    student = {
        "roll_no": roll_no,
        "name": name.strip(),
        "marks": marks,
        "attendance": attendance
    }
    students.append(student)
    return student


def update_student(students, roll_no, name=None, marks=None, attendance=None):
    """Update supplied fields of an existing student."""
    student = find_student(students, roll_no)
    if student is None:
        raise LookupError("Student record not found.")

    if name is not None and name.strip():
        student["name"] = name.strip()
    if marks is not None:
        if len(marks) != 3 or any(mark < 0 or mark > 100 for mark in marks):
            raise ValueError("Enter exactly three marks between 0 and 100.")
        student["marks"] = marks
    if attendance is not None:
        if attendance < 0 or attendance > 100:
            raise ValueError("Attendance must be between 0 and 100.")
        student["attendance"] = attendance
    return student


def delete_student(students, roll_no):
    """Delete a student; return True when deleted."""
    student = find_student(students, roll_no)
    if student is None:
        raise LookupError("Student record not found.")
    students.remove(student)
    return True


def generate_report(student):
    """Create a formatted report for one student."""
    average = calculate_average(student["marks"])
    grade = calculate_grade(average)
    return (
        "\n========== STUDENT REPORT ==========\n"
        f"Roll Number : {student['roll_no']}\n"
        f"Name        : {student['name']}\n"
        f"Marks       : {student['marks']}\n"
        f"Average     : {average:.2f}\n"
        f"Grade       : {grade}\n"
        f"Attendance  : {student['attendance']}%\n"
        "===================================="
    )
