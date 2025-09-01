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
        self.courses.append(course)

    def mark_attendance(self, course, status):
        if course in self.courses:
            self.attendance[course] = status
        else:
            print(f"{self.name} is not enrolled in {course}")

    
class FeeManagement:
    def _init_(self, course_fees):
        self.course_fees = course_fees
    def pay_fee(self, student, amount):
        student.fees_paid += amount
        print(f"{student.name} paid {amount}. Total Paid: {student.fees_paid}")
        
    def check_balance(self, student):
        total_fee = sum(self.course_fees.get(course, 0) for course in student.courses)
        balance = total_fee - student.fees_paid
        return balance

