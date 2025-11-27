from my_package.validator import is_valid_student_id


class CourseFullError(Exception):
    pass


class Student():
    def __init__(self, student_id, name):

        if not is_valid_student_id(student_id):
            raise ValueError("Invalid student ID")
        else:
            self.student_id = student_id
            self.name = name


class Course():
    def __init__(self, course_name, capacity: int):
        self.students = []
        self.course = course_name
        self.capacity = capacity

    def add_student(self, student):
        if len(self.students) >= self.capacity:
            raise CourseFullError
        else:
            self.students.append(student)

    def log_decorator(func):
        def wrapper():
            func()
        return wrapper

    @log_decorator
    def get_students_names(students):
        return [student.name for student in students]
