# ----------------------------------------------------
# Name: Your Name
# Date: 22-11-2025
# Project: Library Inventory & Borrowing System
# ----------------------------------------------------

# Dictionaries to store books and borrowed records
books = {}
borrowed = {}

# ----------------------------------------------------
# Task 2: Add Book
# ----------------------------------------------------
def add_book():
    print("\n--- Add New Book ---")
    for i in range(5):     # At least 5 books
        print(f"\nEnter details for Book {i+1}:")
        book_id = input("Book ID: ")
        title = input("Title: ")
        author = input("Author: ")
        copies = int(input("Copies: "))

        books[book_id] = {
            "title": title,
            "author": author,
            "copies": copies
        }
    print("\nBooks added successfully!")

# ----------------------------------------------------
# Task 3: Display Book List
# ----------------------------------------------------
def view_books():
    print("\n--- Library Books ---")
    if not books:
        print("No books available.")
        return

    print(f"{'Book ID':<10} {'Title':<20} {'Author':<15} {'Copies':<10}")
    print("-" * 60)
    for bid, info in books.items():
        print(f"{bid:<10} {info['title']:<20} {info['author']:<15} {info['copies']:<10}")

# ----------------------------------------------------
# Task 3: Search Functions
# ----------------------------------------------------
def search_by_id():
    book_id = input("\nEnter Book ID to search: ")
    if book_id in books:
        print("\nBook Found:")
        print(books[book_id])
    else:
        print("Book Not Found")

def search_by_title():
    title = input("\nEnter title or substring: ").lower()

    found = False
    for bid, info in books.items():
        if title in info["title"].lower():
            print("\nBook Found:")
            print(f"{bid} -> {info}")
            found = True

    if not found:
        print("Book Not Found")

# ----------------------------------------------------
# Task 4: Borrow Book
# ----------------------------------------------------
def borrow_book():
    print("\n--- Borrow Book ---")
    student = input("Student Name: ")
    book_id = input("Book ID: ")

    if book_id not in books:
        print("Error: Book does not exist.")
    elif books[book_id]["copies"] <= 0:
        print("Error: No copies available.")
    else:
        books[book_id]["copies"] -= 1
        borrowed[student] = book_id
        print(f"Book borrowed successfully by {student}!")

# ----------------------------------------------------
# Task 5: Return Book
# ----------------------------------------------------
def return_book():
    student = input("Student Name: ")
    book_id = input("Book ID: ")

    if student not in borrowed:
        print("Error: No borrowing record found for this student.")
    elif borrowed[student] != book_id:
        print("Error: This student did not borrow this book.")
    else:
        books[book_id]["copies"] += 1
        del borrowed[student]
        print("Book returned successfully!")

    # List comprehension for borrowed list
    borrowed_list = [f"{s} -> {b}" for s, b in borrowed.items()]
    print("\nCurrent Borrowed Books:")
    print(borrowed_list)

# ----------------------------------------------------
# Task 6: Menu Loop
# ----------------------------------------------------
def menu():
    while True:
        print("\n========== Library Manager ==========")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book by ID")
        print("4. Search Book by Title")
        print("5. Borrow Book")
        print("6. Return Book")
        print("7. Exit")
        print("=====================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            search_by_id()
        elif choice == "4":
            search_by_title()
        elif choice == "5":
            borrow_book()
        elif choice == "6":
            return_book()
        elif choice == "7":
            print("Exiting program... Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

# Run the program
menu()
