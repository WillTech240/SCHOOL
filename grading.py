class GradingSystem:
    def __init__(self):
        self.grades = {}

    def assign_grade(self, student_id, course, score):
        grade, points = self.get_grade(score)
        if student_id not in self.grades:
            self.grades[student_id] = {}
        self.grades[student_id][course] = {"score": score, "grade": grade, "points": points}
        return grade

    def get_grade(self, score):
        if score >= 85: return "A+", 5
        if score >= 80: return "A", 4.5
        if score >= 75: return "B+", 4
        if score >= 70: return "B", 3.5
        if score >= 65: return "C+", 3
        if score >= 60: return "C", 2.5
        if score >= 55: return "D+", 2
        if score >= 50: return "D", 1.5
        return "F", 0

    def view_grades(self, student_id):
        return self.grades.get(student_id, {})
