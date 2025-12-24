# book_management.py

BOOKS_FILE = "books.txt"

# Header line (added if file doesn't exist)
HEADER = "Book ID,Title,Author,Availability Status\n"

# Function to add a new book
def add_book():
    print("\n--- Add a New Book ---")
    book_id = input("Enter Book ID (4 digits): ").zfill(4)
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")
    availability = "Available"

    # Check if book ID already exists
    try:
        with open(BOOKS_FILE, "r", encoding="utf-8") as file:
            for line in file:
                if line.startswith(book_id + ","):
                    print("❌ Book ID already exists. Please try another ID.")
                    return
    except FileNotFoundError:
        pass  # No file yet — that's okay

    with open(BOOKS_FILE, "a", encoding="utf-8") as file:
        file.write(f"{book_id},{title},{author},{availability}\n")

    print("Book added successfully!")

# Function to display all books
def display_books():
    print("\n--- Book Inventory ---")
    try:
        with open(BOOKS_FILE, "r", encoding="utf-8") as file:
            lines = file.readlines()
            if len(lines) <= 1:
                print("No books found.")
                return

            print("\nBook ID | Title | Author | Availability")
            print("-" * 60)
            for line in lines[1:]:  # Skip header
                data = line.strip().split(",")
                if len(data) == 4:
                    print(f"{data[0]} | {data[1]} | {data[2]} | {data[3]}")
                else:
                    print("Skipped a malformed line:", line)
    except FileNotFoundError:
        print("books.txt not found.")

# Optional: Create the file and add a header if it doesn't exist
def initialize_books_file():
    try:
        with open(BOOKS_FILE, "r", encoding="utf-8") as f:
            if f.readline().strip().startswith("Book ID"):
                return
    except FileNotFoundError:
        pass

    with open(BOOKS_FILE, "w", encoding="utf-8") as f:
        f.write(HEADER)
