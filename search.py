from tabulate import tabulate

def search_student(school):
    print("\n---  Search Student Profile ---")
    search_type = input("Search by (1) ID or (2) Name? ")

    if search_type == "1":
        student_id = int(input("Enter Student ID: "))
        student = school.get_student_profile(student_id=student_id)
        if student:
            table = [[
                student.student_id,
                student.name,
                student.age,
                student.email,
                student.phone,
                student.guardian,
                ", ".join(student.courses) if student.courses else "None",
                student.fees_paid
            ]]
            headers = ["ID", "Name", "Age", "Email", "Phone", "Guardian", "Courses", "Fees Paid"]
            print(tabulate(table, headers, tablefmt="fancy_grid"))
        else:
            print("Student not found!")

    elif search_type == "2":
        name = input("Enter Student Name (or part of it): ")
        results = school.get_student_profile(name=name)
        if results:
            table = []
            for student in results:
                table.append([
                    student.student_id,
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
        else:
            print("No students found with that name.")
    else:
        print("Invalid option! Please choose 1 or 2.")
