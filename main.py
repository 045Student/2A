from models.student import Student, GraduateStudent
from managers.student_manager import StudentManager


def main():
    manager = StudentManager()
    student_id_counter = 1

    while True:
        print("Welcome to Student Performance Tracker")
        print("1. Add Student")
        print("2. Remove Student")
        print("3. Add Scores")
        print("4. List All Students")
        print("5. Top Scorer in Subject")
        print("6. Department Average")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            name = input("Enter name: ")
            department = input("Enter department: ")
            is_grad = input("Graduate student?: ").lower() == 'y'
            if is_grad:
                thesis = input("Enter thesis title: ")
                student = GraduateStudent(
                    f"{student_id_counter}", name, department, thesis)
            else:
                student = Student(f"{student_id_counter}", name, department)
            manager.add_student(student)
            student_id_counter += 1
            print("Student added successfully!")
            print(student_id_counter, name)

        elif choice == '2':
            sid = input("Enter student ID to remove: ")
            manager.remove_student(sid)
            print("Student removed.")

        elif choice == '3':
            sid = input("Enter student ID: ")
            subjects = ["M1", "M2", "M3"]
            
            for subject in subjects:
                marks = float(input(f"Enter marks for {subject}: "))
                for s in manager.students:
                    if s.student_id == sid:
                        s.add_score(subject, marks)
                        print(f"{subject} score added.")
                        break
                else:
                    print("Student not found.")

        elif choice == '4':
            for s in manager.list_students():
                print(s)

        elif choice == '5':
            subject = input("Enter subject: ")
            top = manager.get_top_scorer(subject)
            if top:
                print("Top scorer:", top)
            else:
                print("No scores for this subject.")

        elif choice == '6':
            dept = input("Enter department: ")
            avg = manager.get_department_average(dept)
            print(f"Average score for {dept}: {avg:.2f}")

        elif choice == '7':
            print("Exiting...")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
