from student import Student
from course import Course

class School:
    def __init__(self, name):
        self.name = name
        self.students = {}
        self.courses = {}


    def register_student(self, student_id, name, age, email=None, phone=None, guardian=None):
        if student_id not in self.students:
            student = Student(student_id, name, age, email, phone, guardian)
            self.students[student_id] = student
            print(f"{name}, you're registered successfully into Openlabs!")
        else:
            print("Student already registered!")

    def add_course(self, course_id, course_name, fee):
        if course_id not in self.courses:
            course = Course(course_id, course_name, fee)
            self.courses[course_id] = course
            print(f"{course_name} added successfully!")
        else:
            print("Course already exists!")

    def enroll_student_in_course(self, student_id, course_id):
        if student_id in self.students and course_id in self.courses:
            student = self.students[student_id]
            course = self.courses[course_id].course_name
            student.enroll_course(course)
        else:
            print("Invalid student or course ID!")

    def mark_attendance(self, student_id, course_id, status):
        if student_id in self.students and course_id in self.courses:
            student = self.students[student_id]
            course = self.courses[course_id].course_name
            student.mark_attendance(course, status)
        else:
            print("Invalid student or course ID!")

    def manage_fee(self, student_id, amount):
        if student_id in self.students:
            student = self.students[student_id]
            student.pay_fee(amount)
        else:
            print("Student not found!")

    def get_student_profile(self, student_id=None, name=None):
        """Search student by ID or name (partial match)."""
        if student_id is not None:
            return self.students.get(student_id, None)
        
        if name:
            matches = [
                student for student in self.students.values()
                if name.lower() in student.name.lower()
            ]
            return matches if matches else None
        return None

