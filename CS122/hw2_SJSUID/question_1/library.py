from .utils import log_operation  # import log_operation from utils.py


@log_operation
def add_book(library, title, author):  # add a book to the library
    # create a dictionary with title and author keys
    book = {'title': title, 'author': author}
    library.append(book)  # add the book to the library


@log_operation
def remove_book(library, title):
    for book in library:  # look for the book with matching title
        if book['title'] == title:  # if the book is found
            library.remove(book)
            return  # exit after removing the book

    # print error message if book is not found
    print(f"Error: Book '{title}' not found.")


def list_books(library):  # list all books in the library
    if len(library) == 0:
        print("The library is empty.")  # print message if the library is empty
    else:
        for book in library:
            # print each book in the library
            print(f"{book['title']} by {book['author']}")
