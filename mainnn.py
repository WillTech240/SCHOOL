from school import School
from tabulate import tabulate
from grading import GradingSystem
from search import search_student
from auth import authenticate



def main():
    school = School("OpenLabs School")
    grading = GradingSystem()
    
    while True:
        print("\n--- OpenLabs Management System ---")
        print("1. Add Course")
        print("2. Register Student")
        print("3. Enroll Student in Course")
        print("4. Mark Attendance")
        print("5. Manage Fee Payment")
        print("6. View Students")
        print("7. View Courses")
        print("8. Search Student")
        print("9. Assign/View Grades")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            course_id = int(input("Enter Course ID: "))
            name = input("Enter Course Name: ")
            fee = float(input("Enter Course Fee: "))
            school.add_course(course_id, name, fee)

        elif choice == "2":
            student_id = int(input("Enter Student ID: "))
            name = input("Enter Student Name: ")
            age = int(input("Enter Student Age: "))
            email = input("Enter Email: ")
            phone = input("Enter Phone: ")
            guardian = input("Enter Guardian's Name: ")
            school.register_student(student_id, name, age, email, phone, guardian)

        elif choice == "3":
            student_id = int(input("Enter Student ID: "))
            course_id = int(input("Enter Course ID: "))
            school.enroll_student_in_course(student_id, course_id)

        elif choice == "4":
            student_id = int(input("Enter Student ID: "))
            course_id = int(input("Enter Course ID: "))
            status = input("Enter Attendance Status (Present/Absent): ")
            school.mark_attendance(student_id, course_id, status)

        elif choice == "5":
            student_id = int(input("Enter Student ID: "))
            amount = float(input("Enter Fee Amount: "))
            school.manage_fee(student_id, amount)

        elif choice == "6":
            print("\n--- Students ---")
            table = []
            for s_id, student in school.students.items():
                table.append([
                    s_id,
                    student.name,
                    student.age,
                    student.email,
                    student.phone,
                    student.guardian,
                    ", ".join(student.courses) if student.courses else "None",
                    student.fees_paid
                ])
            headers = ["ID", "Name", "Age", "Email", "Phone", "Guardian", "Courses", "Fees Paid"]
            print(tabulate(table, headers, tablefmt="fancy_grid"))

        elif choice == "7":
            print("\n--- Courses ---")
            table = []
            for c_id, course in school.courses.items():
                table.append([c_id, course.course_name, course.fee])
            headers = ["Course ID", "Course Name", "Fee"]
            print(tabulate(table, headers, tablefmt="fancy_grid"))

        elif choice == "8":
            search_student(school)

        elif choice == "9":
            print("\n---  Grading System ---")
            action = input("Do you want to (1) Assign Grade or (2) View Grades? ")
            if action == "1":
                student_id = int(input("Enter Student ID: "))
                course = input("Enter Course Name: ")
                score = float(input("Enter Score: "))
                grading.assign_grade(student_id, course, score)
            elif action == "2":
                student_id = int(input("Enter Student ID: "))
                grading.view_student_grades(student_id)
            else:
                print("Invalid choice.")

        elif choice == "0":
            print("Exiting system. Goodbye!")
            break

        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
