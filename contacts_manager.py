import json
import re
import csv
from datetime import datetime

FILE_NAME = "contacts_data.json"

# ---------------- VALIDATION ----------------
def validate_phone(phone):
    digits = re.sub(r'\D', '', phone)
    return (10 <= len(digits) <= 15, digits)

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email)

# ---------------- FILE HANDLING ----------------
def load_contacts():
    try:
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except:
        return {}

def save_contacts(contacts):
    with open(FILE_NAME, "w") as f:
        json.dump(contacts, f, indent=4)

# ---------------- CRUD OPERATIONS ----------------
def add_contact(contacts):
    name = input("Enter name: ").strip().title()

    if name in contacts:
        print("Contact already exists!")
        return

    while True:
        phone = input("Enter phone: ")
        valid, phone = validate_phone(phone)
        if valid:
            break
        print("Invalid phone!")

    email = input("Enter email (optional): ")
    if email and not validate_email(email):
        print("Invalid email! Skipping...")
        email = ""

    contacts[name] = {
        "phone": phone,
        "email": email,
        "created": datetime.now().isoformat()
    }

    print("✅ Contact added!")

def search_contact(contacts):
    term = input("Search name: ").lower()
    found = False

    for name, info in contacts.items():
        if term in name.lower():
            print(f"\n{name}")
            print("Phone:", info["phone"])
            print("Email:", info["email"])
            found = True

    if not found:
        print("No contact found!")

def update_contact(contacts):
    name = input("Enter name to update: ").title()

    if name not in contacts:
        print("Not found!")
        return

    phone = input("New phone: ")
    valid, phone = validate_phone(phone)

    if valid:
        contacts[name]["phone"] = phone

    email = input("New email: ")
    if validate_email(email):
        contacts[name]["email"] = email

    print("✅ Updated!")

def delete_contact(contacts):
    name = input("Enter name to delete: ").title()

    if name in contacts:
        del contacts[name]
        print("Deleted!")
    else:
        print("Not found!")

def display_all(contacts):
    if not contacts:
        print("No contacts!")
        return

    for name, info in contacts.items():
        print("\n-----------------")
        print("Name:", name)
        print("Phone:", info["phone"])
        print("Email:", info["email"])

# ---------------- EXTRA FEATURES ----------------
def export_csv(contacts):
    with open("contacts.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Phone", "Email"])

        for name, info in contacts.items():
            writer.writerow([name, info["phone"], info["email"]])

    print("✅ Exported to contacts.csv")

def show_stats(contacts):
    print("\nTotal Contacts:", len(contacts))

# ---------------- MAIN MENU ----------------
def main():
    contacts = load_contacts()

    while True:
        print("\n===== CONTACT MANAGER =====")
        print("1. Add")
        print("2. Search")
        print("3. Update")
        print("4. Delete")
        print("5. View All")
        print("6. Export CSV")
        print("7. Stats")
        print("8. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            search_contact(contacts)
        elif choice == "3":
            update_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            display_all(contacts)
        elif choice == "6":
            export_csv(contacts)
        elif choice == "7":
            show_stats(contacts)
        elif choice == "8":
            save_contacts(contacts)
            print("Saved & Exit!")
            break
        else:
            print("Invalid choice!")

# ---------------- RUN ----------------
if __name__ == "__main__":
    main()