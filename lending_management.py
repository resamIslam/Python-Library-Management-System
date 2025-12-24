from datetime import datetime

def get_valid_date(prompt):
    while True:
        date_input = input(prompt).strip()
        try:
            # Strictly match YYYY-MM-DD format
            valid_date = datetime.strptime(date_input, "%Y-%m-%d")
            return date_input  # Return as string if you just want the text
        except ValueError:
            print("Invalid date format or non-existent date. Please use YYYY-MM-DD.")

BOOKS_FILE = "books.txt"
MEMBERS_FILE = "members.txt"
LENDING_FILE = "lending.txt"

LENDING_HEADER = "Book ID         Member ID       Lending Date        Return Date\n"

def initialize_lending_file():
    try:
        with open(LENDING_FILE, "r") as file:
            if file.readline().strip().startswith("Book ID"):
                return
    except FileNotFoundError:
        pass

    with open(LENDING_FILE, "w") as file:
        file.write(LENDING_HEADER)


def lend_book():
    print("\n--- Lend a Book ---")
    book_id = input("Enter Book ID (e.g., 0001): ").strip()
    member_id = input("Enter Member ID (e.g., 2500001): ").strip()
    lending_date = get_valid_date("Enter Lending Date (YYYY-MM-DD): ")

    
    books = []
    book_found = False
    book_available = False

    with open(BOOKS_FILE, "r") as file:
        books = file.readlines()

    for line in books[1:]:  # Skip header
        data = line.strip().split(",")
        if data[0] == book_id:
            book_found = True
            if data[3].strip().lower() == "available":
                book_available = True
            break

    if not book_found:
        print("Book not found.")
        return
    if not book_available:
        print("Book is not available.")
        return

    
    members = []
    member_found = False
    member_active = False

    with open(MEMBERS_FILE, "r") as file:
        members = file.readlines()

    for line in members[1:]:  # Skip header
        data = line.strip().split(",")
        if data[0] == member_id:
            member_found = True
            if data[3].strip().lower() == "active":
                member_active = True
            break

    if not member_found:
        print("Member not found.")
        return
    if not member_active:
        print("Member is not active.")
        return

    # Update lending.txt
    with open(LENDING_FILE, "a") as file:
        record = f"{book_id:<15}{member_id:<15}{lending_date:<20}{'':<15}\n"
        file.write(record)

    # Update books.txt to set book as Borrowed
    updated_books = [books[0]]  # keep header
    for line in books[1:]:
        data = line.strip().split(",")
        if data[0] == book_id:
            data[3] = "Borrowed"
        updated_books.append(",".join(data) + "\n")

    with open(BOOKS_FILE, "w") as file:
        file.writelines(updated_books)

    print("Book lent successfully!")


def return_book():
    print("\n--- Return a Book ---")
    book_id = input("Enter Book ID to return: ").strip()
    return_date = get_valid_date("Enter Return Date (YYYY-MM-DD): ")

    # Read and update lending records
    try:
        with open(LENDING_FILE, "r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print("lending.txt not found.")
        return

    updated_records = [lines[0]]  # Keep header
    found = False

    for line in lines[1:]:
        data = line.strip().split()
        if len(data) >= 3 and data[0] == book_id and (len(data) < 4 or data[3] == ""):
            # Update this record with return date
            new_line = (
                f"{data[0].ljust(15)}"
                f"{data[1].ljust(15)}"
                f"{data[2].ljust(20)}"
                f"{return_date.ljust(15)}\n"
            )
            updated_records.append(new_line)
            found = True
        else:
            updated_records.append(line)

    if not found:
        print("Lending record not found or already returned.")
        return

    with open(LENDING_FILE, "w") as file:
        file.writelines(updated_records)

    # Also update book availability
    with open(BOOKS_FILE, "r") as file:
        books = file.readlines()

    updated_books = [books[0]]
    for line in books[1:]:
        parts = line.strip().split(",")
        if parts[0] == book_id:
            parts[3] = "Available"
        updated_books.append(",".join(parts) + "\n")

    with open(BOOKS_FILE, "w") as file:
        file.writelines(updated_books)

    print("Book returned successfully!")


def display_lending_records():
    print("\n--- Lending Records ---")
    try:
        with open(LENDING_FILE, "r") as file:
            lines = file.readlines()
            if len(lines) <= 1:
                print("No lending records found.")
                return
            for line in lines:
                print(line.strip())
    except FileNotFoundError:
        print("lending.txt not found.")

if __name__ == "__main__":
    while True:
        print("\n=== Lending Management ===")
        print("1. Lend a Book")
        print("2. Return A Book")
        print("3. Lending Records")
        print("4. Exit Lending Management")

        choice = input("Choose an option (1–4): ")

        if choice == "1":
            lend_book()
        elif choice == "2":
            return_book()
        elif choice == "3":
            display_lending_records()
        elif choice == "4":
            print("Exiting Lending Management Module...")
            break
        else:
            print("Invalid choice.")