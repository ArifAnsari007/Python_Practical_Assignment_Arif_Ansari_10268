# Name: __________  Roll No: __________  Unit: 3  Question: 3.3
from datetime import date, timedelta

class Book:
    def __init__(self, isbn, title, author):
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def valid_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)

class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed = {}
        self.fine = 0

class Library:
    loan_days = 14

    def __init__(self):
        self.books = []
        self.log = []

    @classmethod
    def set_loan_days(cls, days):
        cls.loan_days = days

    def add_book(self, book):
        if not Book.valid_isbn(book.isbn):
            print("Invalid ISBN.")
            return
        self.books.append(book)

    def search(self, keyword):
        return [b for b in self.books
                if keyword.lower() in b.title.lower()
                or keyword.lower() in b.author.lower()]

    def issue(self, book, member):
        if not book.available:
            print("Book is unavailable.")
        elif len(member.borrowed) >= 3:
            print("Borrowing limit reached.")
        else:
            book.available = False
            member.borrowed[book.isbn] = (book, date.today())
            self.log.append(f"{member.name} borrowed {book.title}")
            print("Book issued.")

    def return_book(self, isbn, member):
        if isbn not in member.borrowed:
            print("This member has not borrowed that book.")
            return
        book, issue_date = member.borrowed.pop(isbn)
        due_date = issue_date + timedelta(days=self.loan_days)
        late_days = max(0, (date.today() - due_date).days)
        member.fine += late_days * 2
        book.available = True
        self.log.append(f"{member.name} returned {book.title}; fine Rs.{late_days * 2}")
        print("Returned. Fine added: Rs.", late_days * 2)

library = Library()
library.add_book(Book("1234567890", "Python Basics", "Guido"))
library.add_book(Book("1234567890123", "Data Science", "John"))
member = Member("Student")

while True:
    print("\n1.Search 2.Issue 3.Return 4.Show fine 5.Transaction log 0.Exit")
    ch = input("Choice: ")
    if ch == "0": break
    elif ch == "1":
        key = input("Title/author: ")
        for b in library.search(key):
            print(b.isbn, b.title, b.author, "Available" if b.available else "Issued")
    elif ch == "2":
        isbn = input("ISBN: ")
        book = next((b for b in library.books if b.isbn == isbn), None)
        if book: library.issue(book, member)
        else: print("Book not found.")
    elif ch == "3":
        library.return_book(input("ISBN: "), member)
    elif ch == "4":
        print("Fine balance: Rs.", member.fine)
    elif ch == "5":
        print("\n".join(library.log) if library.log else "No transactions.")
    else:
        print("Invalid choice.")
