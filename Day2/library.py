class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book: str) -> int:
        self.books.append(book)
        return len(self.books)

    def remove_book(self, book: str):
        if book in self.books:
            self.books.remove(book)
            print(f"Remove book: {book}")
        else:
            print(f"Book {book} is not found.")

    def display_books(self):
        if not self.books:  #list 可以直接判定为空
            print("There's not any book in the library.")
        else:
            count = len(self.books)
            print(f"Total: {count}, there\'re books as below:\n")
            for idx in range(count):
                # print(f"{idx+1}: ", self.books[idx])
                print(f"{idx + 1}: {self.books[idx]}")

library = Library()
for i in range(3):
    book = input(f"{i+1}: Please input book name: ")
    total = library.add_book(book)
    print("Total is: ", total)
library.display_books()
