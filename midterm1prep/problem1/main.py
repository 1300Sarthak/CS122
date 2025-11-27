class InvalidGradeError(Exception):
    pass


class Student():

    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

        if grade < 0 or grade > 100:
            raise InvalidGradeError('Grade Must be between 0 to 100')

    def has_passed(self):
        if self.grade >= 60:
            return True
        else:
            return False


class Course():
    course_name = []
    students = []

    def enroll(self, student):
        self.students.appened(student)

    @log_action
    def average_grade(self):
        if len(students) == 0:
            return 0
        elif
