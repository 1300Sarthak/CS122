import re


def is_valid_student_id(student_id):

    pattern = r"^S\d{5}$"

    if re.fullmatch(pattern, student_id):
        return True
    else:
        return False
