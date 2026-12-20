
# Name: Saurav Kumar
# ERP ID: RU-25-11755
# Unit: 3
# Question: 3.3

from datetime import date, timedelta

class Book:
    def __init__(self, isbn, title, author):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) == 13


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []
        self.fine_balance = 0


class Library:
    loan_days = 14

    def __init__(self):
        self.books = []
        self.members = []
        self.logs = []

    @classmethod
    def set_loan_days(cls, days):
        cls.loan_days = days

    def add_book(self, book):
        self.books.append(book)

    def add_member(self, member):
        self.members.append(member)

    def search_book(self, keyword):
        for book in self.books:
            if keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower():
                print(book.title, "-", book.author,
                      "| Available:", book.available)

    def issue_book(self, isbn, member_id):
        book = next((b for b in self.books if b.isbn == isbn), None)
        member = next((m for m in self.members if m.member_id == member_id), None)

        if not book or not member:
            print("Book or Member not found!")
        elif not book.available:
            print("Book is not available!")
        elif len(member.borrowed_books) >= 3:
            print("Borrowing limit reached!")
        else:
            book.available = False
            due_date = date.today() + timedelta(days=Library.loan_days)
            member.borrowed_books.append((book, due_date))
            self.logs.append("Issued: " + book.title)
            print("Book issued successfully!")
            print("Due Date:", due_date)

    def return_book(self, isbn, member_id):
        member = next((m for m in self.members if m.member_id == member_id), None)

        if not member:
            print("Member not found!")
            return

        for item in member.borrowed_books:
            book, due_date = item

            if book.isbn == isbn:
                today = date.today()
                late_days = max(0, (today - due_date).days)
                fine = late_days * 5

                member.fine_balance += fine
                book.available = True
                member.borrowed_books.remove(item)

                self.logs.append("Returned: " + book.title)
                print("Book returned successfully!")
                print("Fine:", fine)
                return

        print("This book was not borrowed by this member!")


library = Library()

library.add_book(Book("1234567890123", "Python Programming", "John"))
library.add_book(Book("2345678901234", "Data Structures", "James"))
library.add_book(Book("3456789012345", "Java Basics", "Robert"))

library.add_member(Member("101", "Saurav"))
library.add_member(Member("102", "Rahul"))

while True:
    print("\n--- LIBRARY MANAGEMENT SYSTEM ---")
    print("1. Search Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Show Transaction Logs")
    print("5. Update Loan Days")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        keyword = input("Enter title or author: ")
        library.search_book(keyword)

    elif choice == "2":
        isbn = input("Enter ISBN: ")
        member_id = input("Enter Member ID: ")
        library.issue_book(isbn, member_id)

    elif choice == "3":
        isbn = input("Enter ISBN: ")
        member_id = input("Enter Member ID: ")
        library.return_book(isbn, member_id)

    elif choice == "4":
        print("\nTransaction History:")
        for log in library.logs:
            print(log)

    elif choice == "5":
        days = int(input("Enter new loan days: "))
        if days > 0:
            Library.set_loan_days(days)
            print("Loan days updated!")
        else:
            print("Invalid days!")

    elif choice == "6":
        print("Library System Closed!")
        break

    else:
        print("Invalid Choice!")
