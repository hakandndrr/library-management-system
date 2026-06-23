from database import init_db
import library_service as lib

init_db()

while True:
    print("\n--- LIBRARY SYSTEM ---")
    print("1. Add Book")
    print("2. List Books")
    print("3. Add Member")
    print("4. Borrow Book")
    print("0. Exit")

    choice = input("Select: ")

    if choice == "1":
        title = input("Book Title: ")
        author = input("Author: ")
        lib.add_book(title, author)
        print("Book added!")

    elif choice == "2":
        books = lib.list_books()
        for b in books:
            print(b)

    elif choice == "3":
        name = input("Member Name: ")
        lib.add_member(name)
        print("Member added!")

    elif choice == "4":
        book_id = int(input("Book ID: "))
        member_id = int(input("Member ID: "))
        lib.borrow_book(book_id, member_id)
        print("Book borrowed!")

    elif choice == "0":
        break