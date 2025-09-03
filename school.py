class Student:
    def __init__(self, student_id, name, age, email=None, phone=None, guardian=None):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.email = email
        self.phone = phone
        self.guardian = guardian
        self.courses = []
        self.attendance = {}
        self.fees_paid = 0

    def enroll_course(self, course):
        if course not in self.courses:
            self.courses.append(course)

    def mark_attendance(self, course, status):
        if course in self.courses:
            self.attendance[course] = status

class Course:
    def __init__(self, course_id, name, fee):
        self.course_id = course_id
        self.name = name
        self.fee = fee

class School:
    def __init__(self, name):
        self.name = name
        self.students = {}
        self.courses = {}

    def register_student(self, student_id, name, age, email=None, phone=None, guardian=None):
        if student_id not in self.students:
            self.students[student_id] = Student(student_id, name, age, email, phone, guardian)
            return True
        return False

    def add_course(self, course_id, name, fee):
        if course_id not in self.courses:
            self.courses[course_id] = Course(course_id, name, fee)
            return True
        return False

    def enroll_student_in_course(self, student_id, course_id):
        if student_id in self.students and course_id in self.courses:
            student = self.students[student_id]
            course_name = self.courses[course_id].name
            student.enroll_course(course_name)
            return True
        return False

    def mark_attendance(self, student_id, course_id, status):
        if student_id in self.students and course_id in self.courses:
            student = self.students[student_id]
            course_name = self.courses[course_id].name
            student.mark_attendance(course_name, status)
            return True
        return False

    def manage_fee(self, student_id, amount):
        if student_id in self.students:
            self.students[student_id].fees_paid += amount
            return True
        return False

    def get_student_profile(self, student_id=None, name=None):
        if student_id:
            return self.students.get(student_id)
        if name:
            return [s for s in self.students.values() if name.lower() in s.name.lower()]
        return []
