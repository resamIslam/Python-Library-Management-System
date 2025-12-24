import book_management
import lending_management
import member_management

book_management.initialize_books_file()
lending_management.initialize_lending_file()

def start():
    print("=" * 40)
    print("\nWelcome to Sunway Library")
    print("=" * 40)
    username = input("Please key in your username: ")
    return username

username = start()

member_ids = []
with open("members.txt", "r") as file:
    for line in file:
        line = line.strip()
        parts = line.split(",")
        if parts and parts[0].isdigit():
            member_ids.append(parts[0])
        else:
            first_word = line.split()[0]
            if first_word.isdigit():
                member_ids.append(first_word)

# Member login
if username in member_ids:
    print(f"\nWelcome {username} to Sunway Library")
    print("=" * 40)
    print("             LIBRARY SYSTEM      ")
    print("=" * 40)
    print("1. Lend a Book")
    print("2. Return a Book")
    print("3. Display Book Inventory")
    print("4. Exit Program")

    try:
        choice = int(input("Please pick a number from 1 to 4: "))
        match choice:
            case 1:
                lending_management.lend_book()
            case 2:
                lending_management.return_book()
            case 3:
                book_management.display_books()
            case 4:
                print("Exiting program... Goodbye and Have a Nice Day!")
            case _:
                print("Invalid input.. Please pick a number from 1 to 4.")
    except ValueError:
        print("Invalid input. Please enter a number.")

elif username == "admin1234":
    while True:
        password = input("Please key in the password: ")
        if password == "123456":
            print("Welcome Admin to Sunway Library")
            print("=" * 40)
            print("             LIBRARY SYSTEM      ")
            print("=" * 40)
            print("1. Register a New Member")
            print("2. Add a New Book")
            print("3. Display Book Inventory")
            print("4. Display Member Information")
            print("5. Lending Records")
            print("6. Exit Program")

            try:
                choice = int(input("Please pick a number from 1 to 6: "))
                match choice:
                    case 1:
                        member_management.register_member()
                    case 2:
                        book_management.add_book()
                    case 3:
                        book_management.display_books()
                    case 4:
                        member_management.display_members()
                    case 5:
                        lending_management.display_lending_records()
                    case 6:
                        print("Exiting program... Goodbye and Have a Nice Day!")
                    case _:
                        print("Invalid input.. Please pick a number from 1 to 6.")
                break
            except ValueError:
                print("Invalid input. Please enter a number.")
        else:
            print("Password is incorrect, please try again.")

else:
    print("Username Invalid")
    print("Please try again")
