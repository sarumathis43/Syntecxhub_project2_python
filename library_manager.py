import json
import os

# Book Class
class Book:
    def __init__(self, book_id, title, author, issued=False):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.issued = issued

    def to_dict(self):
        return {
            "id": self.book_id,
            "title": self.title,
            "author": self.author,
            "issued": self.issued
        }


# Library Class
class Library:
    def __init__(self, filename="library.json"):
        self.filename = filename
        self.books = self.load_books()

    def load_books(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                return json.load(file)
        return []

    def save_books(self):
        with open(self.filename, "w") as file:
            json.dump(self.books, file, indent=4)

    def add_book(self):
        book_id = input("Enter Book ID: ")

        # Unique ID check
        for book in self.books:
            if book["id"] == book_id:
                print("❌ Book ID already exists!")
                return

        title = input("Enter Title: ")
        author = input("Enter Author: ")

        book = Book(book_id, title, author)
        self.books.append(book.to_dict())
        self.save_books()
        print("✅ Book added successfully!")

    def search_book(self):
        keyword = input("Enter title/author to search: ").lower()
        found = False

        for book in self.books:
            if keyword in book["title"].lower() or keyword in book["author"].lower():
                print(f"ID: {book['id']} | {book['title']} by {book['author']} | Issued: {book['issued']}")
                found = True

        if not found:
            print("❌ No matching books found.")

    def issue_book(self):
        book_id = input("Enter Book ID to issue: ")

        for book in self.books:
            if book["id"] == book_id:
                if book["issued"]:
                    print("❌ Book already issued!")
                else:
                    book["issued"] = True
                    self.save_books()
                    print("✅ Book issued!")
                return

        print("❌ Book not found!")

    def return_book(self):
        book_id = input("Enter Book ID to return: ")

        for book in self.books:
            if book["id"] == book_id:
                if not book["issued"]:
                    print("❌ Book is not issued!")
                else:
                    book["issued"] = False
                    self.save_books()
                    print("✅ Book returned!")
                return

        print("❌ Book not found!")

    def report(self):
        total = len(self.books)
        issued = sum(1 for book in self.books if book["issued"])

        print("\n📊 Library Report")
        print(f"Total Books: {total}")
        print(f"Issued Books: {issued}")
        print(f"Available Books: {total - issued}")


# CLI Menu
def main():
    library = Library()

    while True:
        print("\n===== Library Manager =====")
        print("1. Add Book")
        print("2. Search Book")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Report")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            library.add_book()
        elif choice == "2":
            library.search_book()
        elif choice == "3":
            library.issue_book()
        elif choice == "4":
            library.return_book()
        elif choice == "5":
            library.report()
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()