
books = []

while True:
    print("\n===== LIBRARY MANAGEMENT =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter book name: ")
        books.append({"name": name, "available": True})
        print("Book added successfully!")

    elif choice == "2":
        if not books:
            print("Library is empty!")
        else:
            for book in books:
                status = "Available" if book["available"] else "Borrowed"
                print(book["name"], "-", status)

    elif choice == "3":
        name = input("Enter book name: ")
        found = False

        for book in books:
            if book["name"].lower() == name.lower():
                print("Book found!")
                found = True

        if not found:
            print("Book not found!")

    elif choice == "4":
        name = input("Enter book to borrow: ")

        for book in books:
            if book["name"].lower() == name.lower() and book["available"]:
                book["available"] = False
                print("Book borrowed!")
                break
        else:
            print("Book unavailable!")

    elif choice == "5":
        name = input("Enter book to return: ")

        for book in books:
            if book["name"].lower() == name.lower() and not book["available"]:
                book["available"] = True
                print("Book returned!")
                break
        else:
            print("Borrowed book not found!")

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
      
