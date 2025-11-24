import json
import os

DATA_FILE = "students.json"

def load_students():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_students(students):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(students, f, indent=4)

def input_student():
    name = input("Enter student name: ").strip()
    roll_no = input("Enter roll number: ").strip()
    if not name or not roll_no:
        print("Invalid input for name or roll number.")
        return None
    try:
        marks_math = float(input("Enter marks in Math out of 100: ").strip())
        marks_science = float(input("Enter marks in Science out of 100: ").strip())
        marks_english = float(input("Enter marks in English out of 100: ").strip())
        marks_social = float(input("Enter marks in Social out of 100: ").strip())
        marks_hindi = float(input("Enter marks in Hindi out of 100: ").strip())
        if not (0 <= marks_math <= 100 and 0 <= marks_science <= 100 and 0 <= marks_english <= 100
                and 0 <= marks_social <= 100 and 0 <= marks_hindi <= 100):
            print("Marks must be between 0 and 100.")
            return None
    except (ValueError, TypeError):
        print("Invalid input for marks, please enter numbers.")
        return None

    total = marks_math + marks_science + marks_english + marks_social + marks_hindi
    percentage = (total / 500) * 100

    student = {
        "name": name,
        "roll_no": roll_no,
        "marks": {
            "Math": marks_math,
            "Science": marks_science,
            "English": marks_english,
            "Social": marks_social,
            "Hindi": marks_hindi,
        },
        "total": total,
        "percentage": percentage
    }
    return student

def create_record():
    students = load_students()
    student = input_student()
    if student:
        students.append(student)
        save_students(students)
        print("Student record added.\n")

def list_students():
    students = load_students()
    if not students:
        print("No student records found.\n")
        return
    print("\nStudent Report Cards:")
    for s in students:
        print(f"Name: {s['name']}, Roll No: {s['roll_no']}")
        print(f" Math: {s['marks']['Math']} | Science: {s['marks']['Science']} | English: {s['marks']['English']}")
        print(f" Social: {s['marks']['Social']} | Hindi: {s['marks']['Hindi']}")
        print(f" Total: {s['total']} | Percentage: {s['percentage']:.2f}%\n")

def find_student_index(roll_no):
    students = load_students()
    for i, s in enumerate(students):
        if s['roll_no'] == roll_no:
            return i
    return -1

def update_record():
    students = load_students()
    roll_no = input("Enter roll number of student to update: ").strip()
    if not roll_no:
        print("Invalid input for roll number.")
        return
    idx = find_student_index(roll_no)
    if idx == -1:
        print("Student record not found.\n")
        return

    print("Enter new data (leave blank to keep existing):")
    name = input(f"Enter student name [{students[idx]['name']}]: ").strip()
    if not name:
        name = students[idx]['name']

    try:
        marks_math_input = input(f"Enter marks in Math out of 100 [{students[idx]['marks']['Math']}]: ").strip()
        marks_math = float(marks_math_input) if marks_math_input else students[idx]['marks']['Math']

        marks_science_input = input(f"Enter marks in Science out of 100 [{students[idx]['marks']['Science']}]: ").strip()
        marks_science = float(marks_science_input) if marks_science_input else students[idx]['marks']['Science']

        marks_english_input = input(f"Enter marks in English out of 100 [{students[idx]['marks']['English']}]: ").strip()
        marks_english = float(marks_english_input) if marks_english_input else students[idx]['marks']['English']

        marks_social_input = input(f"Enter marks in Social out of 100 [{students[idx]['marks']['Social']}]: ").strip()
        marks_social = float(marks_social_input) if marks_social_input else students[idx]['marks']['Social']

        marks_hindi_input = input(f"Enter marks in Hindi out of 100 [{students[idx]['marks']['Hindi']}]: ").strip()
        marks_hindi = float(marks_hindi_input) if marks_hindi_input else students[idx]['marks']['Hindi']

        if not (0 <= marks_math <= 100 and 0 <= marks_science <= 100 and 0 <= marks_english <= 100 and
                0 <= marks_social <= 100 and 0 <= marks_hindi <= 100):
            print("Marks must be between 0 and 100.")
            return

    except ValueError:
        print("Invalid input for marks, please enter numbers or leave blank.")
        return

    total = marks_math + marks_science + marks_english + marks_social + marks_hindi
    percentage = (total / 500) * 100

    students[idx] = {
        "name": name,
        "roll_no": roll_no,
        "marks": {
            "Math": marks_math,
            "Science": marks_science,
            "English": marks_english,
            "Social": marks_social,
            "Hindi": marks_hindi,
        },
        "total": total,
        "percentage": percentage
    }
    save_students(students)
    print("Student record updated.\n")

def delete_record():
    students = load_students()
    roll_no = input("Enter roll number of student to delete: ").strip()
    if not roll_no:
        print("Invalid input for roll number.")
        return

    idx = find_student_index(roll_no)
    if idx == -1:
        print("Student record not found.\n")
        return
    
    students.pop(idx)
    save_students(students)
    print("Student record deleted.\n")

def main_menu():
    while True:
        print("=== Student Report Card Generator ===")
        print("1. Add student record")
        print("2. View all report cards")
        print("3. Update student record")
        print("4. Delete student record")
        print("5. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            create_record()
        elif choice == "2":
            list_students()
        elif choice == "3":
            update_record()
        elif choice == "4":
            delete_record()
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Please try again.\n")

if __name__ == "__main__":
    main_menu()
