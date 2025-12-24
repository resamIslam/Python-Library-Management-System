import random

def register_member():
    duplicate = True
    while duplicate:
        member_id = random.randint(2500001, 2599999)
        duplicate = False  # Assume not duplicate

        try:
            with open("members.txt", "r") as file:
                next(file)  # Skip header line
                for line in file:
                    existing_id = line.strip().split(",")[0]
                    if existing_id.isdigit() and int(existing_id) == member_id:
                        duplicate = True
                        break
        except FileNotFoundError:
            print("\nFile members.txt not found! It will be created.")
            break  # If file doesn't exist, no duplicates

    name = input("Please enter Full Name: ")
    contact = input("Please enter Contact (email/phone): ")
    status = "Active"

    if duplicate:  # Check duplication
        print("\nMember ID already exists. Please use a different one.")
    else:
        with open("members.txt", "a") as file:
            file.write(f"\n{member_id},{name},{contact},{status}")  # Add member information into members.txt
        print("\nMember registered successfully!")

def display_members():
    try:
        with open("members.txt", "r") as file:
            print("\n--- Member List ---\n")
            lines = file.readlines()

            for index, line in enumerate(lines):
                if index == 0:
                    continue  # Skip header line

                line = line.strip()
                if not line:
                    continue

                data = line.split(",")
                if len(data) == 4:
                    print(f"MemberID: {data[0]} | Name: {data[1]} | Contact: {data[2]} | Status: {data[3]}")
                else:
                    print("Skipped a malformed line:", line)

    except FileNotFoundError:
        print("\n'members.txt' not found.")



if __name__ == "__main__":
    while True:
        print("\n=== Member Management ===")
        print("1. Register a New Member")
        print("2. Display All Members")
        print("3. Exit")

        choice = input("Choose an option (1–3): ")

        if choice == "1":
            register_member()
        elif choice == "2":
            display_members()
        elif choice == "3":
            print("Exiting Member Module...")
            break
        else:
            print("Invalid choice.")