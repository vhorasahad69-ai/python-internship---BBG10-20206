class Library:
    def __init__(self):
        self.__books = []

    def add_book(self, title):

    self.__books.append(title)
        print(title, "added successfully")

    def remove_book(self, title):
        if title in self.__books:

    self.__books.remove(title)
        print(title, "removed successfuly")
    else:
        print("Book not found")

    def list_books(self):
        print("Available Books:")
        for book in self.__books:
            print(book)

    library = Library()

    librery.add_book("Python")
    library.add_book("Java")
    librery.add_book("C++")

    librery.list_books()

    librery.remove_book("Java")

    librery.list_books()