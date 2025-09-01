class GradingSystem:
    def __init__(self):
        self.grades = {}

    def assign_grade(self, student_id, course, score):
        grade, grade_point = self.get_grade(score)
        if student_id not in self.grades:
            self.grades[student_id] = {}
        self.grades[student_id][course] = {"score": score, "grade": grade, "points": grade_point}
        print(f"Grade assigned: {grade} for {course} (Score: {score})")

    def get_grade(self, score):
        if 85 <= score <= 100:
            return "A+", 5.0
        elif 80 <= score <= 84:
            return "A", 4.5
        elif 75 <= score <= 79:
            return "B+", 4.0
        elif 70 <= score <= 74:
            return "B", 3.5
        elif 65 <= score <= 69:
            return "C+", 3.0
        elif 60 <= score <= 64:
            return "C", 2.5
        elif 55 <= score <= 59:
            return "D+", 2.0
        elif 50 <= score <= 54:
            return "D", 1.5
        else:
            return "F", 0.0

    def view_student_grades(self, student_id):
        if student_id in self.grades:
            print("\n Student Grades:")
            for course, details in self.grades[student_id].items():
                print(f"{course}: {details['score']} -> {details['grade']} (Points: {details['points']})")
        else:
            print(" No grades found for this student.")
