from my_package.validator import is_valid_memeber_id


class LibraryFullError(Exception):
    pass


class Member:

    def __init__(self, member_id, name):
        if member_id is not is_valid_memeber_id:
            raise ValueError
        else:
            self.name = member_id
            self.name = name


def log_action(func):
    def wrapper(*args, **kwargs):
        print(f'[LOG] Executing: {func.__name__}')
        res = func(*args, **kwargs)
        return res
    return wrapper


class Library:
    def __init__(self, library_name: str, capacity: int):
        self.library_name = library_name
        self.capacity = int(capacity)
        self.members = []

    def add_member(self, member):
        if len(self.members) >= self.capacity:
            raise LibraryFullError
        else:
            self.members.append(member)

    @log_action
    def get_member_names(self):
        return [i.name for i in self.members]
