import tkinter as tk
from tkinter import ttk, messagebox
from school import School
from grading import GradingSystem
from search import search_student

class SchoolApp:
    def __init__(self, master, username):
        self.master = master
        self.master.title(f"School Management - {username}")
        self.master.geometry("900x600")

        self.school = School("OpenLabs School")
        self.grading = GradingSystem()

        self.tab_control = ttk.Notebook(master)
        self.create_tabs()
        self.tab_control.pack(expand=1, fill="both")

    def create_tabs(self):
        self.tab_add_course()
        self.tab_register_student()
        self.tab_view_students()
        self.tab_view_courses()
        self.tab_enroll_attendance_fee()
        self.tab_grading()
        self.tab_search()

    def tab_add_course(self):
        tab = ttk.Frame(self.tab_control)
        self.tab_control.add(tab, text="Add Course")

        tk.Label(tab, text="Course ID:").grid(row=0, column=0, padx=5, pady=5)
        course_id = tk.Entry(tab)
        course_id.grid(row=0, column=1)

        tk.Label(tab, text="Course Name:").grid(row=1, column=0, padx=5, pady=5)
        course_name = tk.Entry(tab)
        course_name.grid(row=1, column=1)

        tk.Label(tab, text="Fee:").grid(row=2, column=0, padx=5, pady=5)
        course_fee = tk.Entry(tab)
        course_fee.grid(row=2, column=1)

        def add_course_action():
            try:
                cid = int(course_id.get())
                name = course_name.get()
                fee = float(course_fee.get())
                if self.school.add_course(cid, name, fee):
                    messagebox.showinfo("Success", f"{name} added!")
                else:
                    messagebox.showwarning("Warning", "Course exists!")
            except Exception as e:
                messagebox.showerror("Error", f"Invalid input: {e}")

        tk.Button(tab, text="Add Course", command=add_course_action).grid(row=3, column=0, columnspan=2, pady=10)

    def tab_register_student(self):
        tab = ttk.Frame(self.tab_control)
        self.tab_control.add(tab, text="Register Student")
        labels = ["Student ID", "Name", "Age", "Email", "Phone", "Guardian"]
        entries = {}

        for i, label in enumerate(labels):
            tk.Label(tab, text=label+":").grid(row=i, column=0, padx=5, pady=5)
            entry = tk.Entry(tab)
            entry.grid(row=i, column=1)
            entries[label] = entry

        def register_action():
            try:
                sid = int(entries["Student ID"].get())
                name = entries["Name"].get()
                age = int(entries["Age"].get())
                email = entries["Email"].get()
                phone = entries["Phone"].get()
                guardian = entries["Guardian"].get()
                if self.school.register_student(sid, name, age, email, phone, guardian):
                    messagebox.showinfo("Success", f"{name} registered!")
                else:
                    messagebox.showwarning("Warning", "Student exists!")
            except Exception as e:
                messagebox.showerror("Error", f"Invalid input: {e}")

        tk.Button(tab, text="Register Student", command=register_action).grid(row=len(labels), column=0, columnspan=2, pady=10)

    def tab_view_students(self):
        tab = ttk.Frame(self.tab_control)
        self.tab_control.add(tab, text="View Students")
        tree = ttk.Treeview(tab, columns=("ID","Name","Age","Email","Phone","Guardian","Courses","Fees"), show="headings")
        for col in tree["columns"]:
            tree.heading(col, text=col)
            tree.column(col, width=100)
        tree.pack(expand=1, fill="both")

        def refresh():
            tree.delete(*tree.get_children())
            for s in self.school.students.values():
                tree.insert("", "end", values=(s.student_id, s.name, s.age, s.email, s.phone, s.guardian, ", ".join(s.courses), s.fees_paid))
        tk.Button(tab, text="Refresh", command=refresh).pack(pady=5)

    def tab_view_courses(self):
        tab = ttk.Frame(self.tab_control)
        self.tab_control.add(tab, text="View Courses")
        tree = ttk.Treeview(tab, columns=("ID","Name","Fee"), show="headings")
        for col in tree["columns"]:
            tree.heading(col, text=col)
            tree.column(col, width=150)
        tree.pack(expand=1, fill="both")

        def refresh():
            tree.delete(*tree.get_children())
            for c in self.school.courses.values():
                tree.insert("", "end", values=(c.course_id, c.name, c.fee))
        tk.Button(tab, text="Refresh", command=refresh).pack(pady=5)

    def tab_enroll_attendance_fee(self):
        tab = ttk.Frame(self.tab_control)
        self.tab_control.add(tab, text="Enroll / Attendance / Fee")
        # Simplified UI for demo purposes
        tk.Label(tab, text="Student ID:").grid(row=0,column=0)
        student_id = tk.Entry(tab)
        student_id.grid(row=0,column=1)
        tk.Label(tab, text="Course ID:").grid(row=1,column=0)
        course_id = tk.Entry(tab)
        course_id.grid(row=1,column=1)
        tk.Label(tab, text="Attendance (Present/Absent):").grid(row=2,column=0)
        attendance_entry = tk.Entry(tab)
        attendance_entry.grid(row=2,column=1)
        tk.Label(tab, text="Fee Amount:").grid(row=3,column=0)
        fee_entry = tk.Entry(tab)
        fee_entry.grid(row=3,column=1)

        def enroll_action():
            try:
                sid = int(student_id.get())
                cid = int(course_id.get())
                if self.school.enroll_student_in_course(sid, cid):
                    messagebox.showinfo("Success","Enrollment done")
                else:
                    messagebox.showwarning("Warning","Invalid IDs")
            except Exception as e:
                messagebox.showerror("Error",str(e))

        def attendance_action():
            try:
                sid = int(student_id.get())
                cid = int(course_id.get())
                status = attendance_entry.get()
                if self.school.mark_attendance(sid, cid, status):
                    messagebox.showinfo("Success","Attendance marked")
                else:
                    messagebox.showwarning("Warning","Invalid IDs")
            except Exception as e:
                messagebox.showerror("Error",str(e))

        def fee_action():
            try:
                sid = int(student_id.get())
                amount = float(fee_entry.get())
                if self.school.manage_fee(sid, amount):
                    messagebox.showinfo("Success","Fee recorded")
                else:
                    messagebox.showwarning("Warning","Student not found")
            except Exception as e:
                messagebox.showerror("Error",str(e))

        tk.Button(tab,text="Enroll",command=enroll_action).grid(row=4,column=0)
        tk.Button(tab,text="Mark Attendance",command=attendance_action).grid(row=4,column=1)
        tk.Button(tab,text="Add Fee",command=fee_action).grid(row=4,column=2)

    def tab_grading(self):
        tab = ttk.Frame(self.tab_control)
        self.tab_control.add(tab, text="Grades")
        tk.Label(tab,text="Student ID:").grid(row=0,column=0)
        student_id = tk.Entry(tab)
        student_id.grid(row=0,column=1)
        tk.Label(tab,text="Course Name:").grid(row=1,column=0)
        course_name = tk.Entry(tab)
        course_name.grid(row=1,column=1)
        tk.Label(tab,text="Score:").grid(row=2,column=0)
        score_entry = tk.Entry(tab)
        score_entry.grid(row=2,column=1)

        def assign_grade():
            try:
                sid = int(student_id.get())
                course = course_name.get()
                score = float(score_entry.get())
                grade = self.grading.assign_grade(sid, course, score)
                messagebox.showinfo("Grade Assigned", f"{grade} assigned to {course}")
            except Exception as e:
                messagebox.showerror("Error",str(e))

        def view_grade():
            try:
                sid = int(student_id.get())
                grades = self.grading.view_grades(sid)
                if grades:
                    msg = "\n".join([f"{c}: {v['score']} -> {v['grade']}" for c,v in grades.items()])
                    messagebox.showinfo("Grades", msg)
                else:
                    messagebox.showinfo("Grades","No grades found")
            except Exception as e:
                messagebox.showerror("Error",str(e))

        tk.Button(tab,text="Assign Grade",command=assign_grade).grid(row=3,column=0)
        tk.Button(tab,text="View Grades",command=view_grade).grid(row=3,column=1)

    def tab_search(self):
        tab = ttk.Frame(self.tab_control)
        self.tab_control.add(tab, text="Search Student")
        tk.Label(tab,text="Search by ID:").grid(row=0,column=0)
        id_entry = tk.Entry(tab)
        id_entry.grid(row=0,column=1)
        tk.Label(tab,text="Or Name:").grid(row=1,column=0)
        name_entry = tk.Entry(tab)
        name_entry.grid(row=1,column=1)

        tree = ttk.Treeview(tab, columns=("ID","Name","Age","Email","Phone","Guardian","Courses","Fees"), show="headings")
        for col in tree["columns"]:
            tree.heading(col, text=col)
            tree.column(col,width=100)
        tree.grid(row=3,column=0,columnspan=2)

        def search_action():
            tree.delete(*tree.get_children())
            sid = id_entry.get()
            name = name_entry.get()
            results = search_student(self.school, int(sid) if sid else None, name if name else None)
            if results:
                if not isinstance(results,list):
                    results = [results]
                for s in results:
                    tree.insert("", "end", values=(s.student_id, s.name, s.age, s.email, s.phone, s.guardian, ", ".join(s.courses), s.fees_paid))

        tk.Button(tab,text="Search",command=search_action).grid(row=2,column=0,columnspan=2,pady=5)
