import re


def is_valid_member_id(member_id):
    pattern = r'^M*\d{4}$'

    if re.match(pattern, member_id):
        return True
    else:
        return False
