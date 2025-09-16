def log_operation(func):
    def wrapper(*args, **kwargs):
        # print log before the function executes
        print(f"Executing {func.__name__}...")
        # call the original function and return its result
        return func(*args, **kwargs)
    return wrapper


# lambda function to filter books by author (my IDE keeps convertuing it to a regular function, but i had written filter_by_author = lambda library, author: [book for book in library if book['author'] == author])
def filter_by_author(library, author): return [
    book for book in library if book['author'] == author]


def book_generator(library):
    for book in library:
        yield book  # yield one book at a time from the library
