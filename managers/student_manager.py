class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def remove_student(self, student_id):
        self.students = [
            s for s in self.students if s.student_id != student_id]

    def find_student_by_name(self, name):
        return [s for s in self.students if s.name.lower() == name.lower()]

    def list_students(self):
        return self.students

    def get_top_scorer(self, subject):
        top_student = None
        top_score = -1
        for student in self.students:
            if subject.lower in student.scores and student.scores[subject] > top_score:
                top_score = student.scores[subject]
                top_student = student
        return top_student

    def get_department_average(self, department):
        dept_students = [
            s for s in self.students if s.department.lower() == department.lower()]
        if not dept_students:
            return 0
        return sum(s.get_average_score() for s in dept_students) / len(dept_students)
