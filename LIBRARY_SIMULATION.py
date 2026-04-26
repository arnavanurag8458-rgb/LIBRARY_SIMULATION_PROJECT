#--------- MINI PROJECT (Library Management with Fine System) ---------#

books = {}

#---- Add Book ----#
def add_books():
    name = input("\nEnter book name: ")

    if name in books:
        print(name, "already exists")
    else:
        books[name] = "Available"
        print(name, "added successfully")


#---- Show Books ----#
def show_books():
    if len(books) == 0:
        print("No books available")
    else:
        print("\nLibrary Books:")
        for name, status in books.items():
            print(name, "->", status)


#---- Issue Book ----#
def issue_book():
    if len(books) == 0:
        print("No books available")
        return

    show_books()
    name = input("\nEnter book name to issue: ")

    if name in books:
        if books[name] == "Available":
            books[name] = "Issued"
            print(name, "has been issued")
        else:
            print(name, "already issued")
    else:
        print(name, "not found")


#---- Return Book with Fine ----#
def return_book():
    name = input("\nEnter book name to return: ")

    if name in books:
        if books[name] == "Issued":
            days = int(input("How many days did you keep the book? "))

            fine = 0
            if days > 7:
                fine = (days - 7) * 5

            books[name] = "Available"
            print(name, "returned successfully")

            if fine > 0:
                print("Fine to pay: Rs.", fine)
            else:
                print("No fine")
        else:
            print(name, "was not issued")
    else:
        print(name, "does not belong to library")


#---- Main Menu ----#
def library():
    while True:
        print("\n----- MENU -----")
        print("1. Add Book")
        print("2. Show Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_books()
        elif choice == 2:
            show_books()
        elif choice == 3:
            issue_book()
        elif choice == 4:
            return_book()
        elif choice == 5:
            print("Thank you")
            break
        else:
            print("Invalid choice")

library()
