import json
import csv
import re
import os

contacts = {}

# Validation Functions

def validate_phone(phone):
    return phone.isdigit() and len(phone) == 10

def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)

# CRUD Functions

def add_contact():
    name = input("Enter Name: ")

    if name in contacts:
        print("Contact already exists!")
        return

    phone = input("Enter Phone Number: ")
    if not validate_phone(phone):
        print("Invalid Phone Number!")
        return

    email = input("Enter Email: ")
    if not validate_email(email):
        print("Invalid Email!")
        return

    address = input("Enter Address: ")
    group = input("Enter Group (Family/Friend/Work): ")

    contacts[name] = {
        "phone": phone,
        "email": email,
        "address": address,
        "group": group
    }

    print("Contact Added Successfully!")

def search_contact():
    keyword = input("Enter Name to Search: ").lower()

    found = False

    for name, details in contacts.items():
        if keyword in name.lower():
            print("\nName:", name)
            for key, value in details.items():
                print(f"{key.capitalize()}: {value}")
            found = True

    if not found:
        print("No matching contact found!")

def search_by_phone():
    phone = input("Enter Phone Number: ")

    for name, details in contacts.items():
        if details["phone"] == phone:
            print("\nContact Found:")
            print("Name:", name)
            print(details)
            return

    print("Contact not found!")

def update_contact():
    name = input("Enter Contact Name to Update: ")

    if name not in contacts:
        print("Contact not found!")
        return

    phone = input("New Phone: ")
    email = input("New Email: ")
    address = input("New Address: ")
    group = input("New Group: ")

    contacts[name] = {
        "phone": phone,
        "email": email,
        "address": address,
        "group": group
    }

    print("Contact Updated Successfully!")

def delete_contact():
    name = input("Enter Contact Name to Delete: ")

    if name not in contacts:
        print("Contact not found!")
        return

    confirm = input("Are you sure? (yes/no): ")

    if confirm.lower() == "yes":
        del contacts[name]
        print("Contact Deleted!")
    else:
        print("Deletion Cancelled.")

def display_all():
    if not contacts:
        print("No Contacts Available!")
        return

    print("\n----- ALL CONTACTS -----")

    for name, details in contacts.items():
        print("\nName:", name)
        for key, value in details.items():
            print(f"{key.capitalize()}: {value}")

# File Operations

def save_to_file():
    with open("contacts.json", "w") as file:
        json.dump(contacts, file, indent=4)

    print("Contacts Saved!")

def load_from_file():
    global contacts

    if os.path.exists("contacts.json"):
        with open("contacts.json", "r") as file:
            contacts = json.load(file)

def backup_contacts():
    with open("backup_contacts.json", "w") as file:
        json.dump(contacts, file, indent=4)

    print("Backup Created!")

# CSV Export

def export_to_csv():
    with open("contacts.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(
            ["Name", "Phone", "Email", "Address", "Group"]
        )

        for name, details in contacts.items():
            writer.writerow([
                name,
                details["phone"],
                details["email"],
                details["address"],
                details["group"]
            ])

    print("Exported to CSV Successfully!")

# Statistics

def statistics():
    total = len(contacts)

    groups = {}

    for details in contacts.values():
        group = details["group"]
        groups[group] = groups.get(group, 0) + 1

    print("\nTotal Contacts:", total)

    print("Contacts by Group:")
    for group, count in groups.items():
        print(group, ":", count)

# Main Menu

def main_menu():

    load_from_file()

    while True:

        print("\n========== CONTACT MANAGER ==========")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. Display All Contacts")
        print("6. Save Contacts")
        print("7. Backup Contacts")
        print("8. Search By Phone")
        print("9. Export to CSV")
        print("10. Statistics")
        print("11. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_contact()

        elif choice == "2":
            search_contact()

        elif choice == "3":
            update_contact()

        elif choice == "4":
            delete_contact()

        elif choice == "5":
            display_all()

        elif choice == "6":
            save_to_file()

        elif choice == "7":
            backup_contacts()

        elif choice == "8":
            search_by_phone()

        elif choice == "9":
            export_to_csv()

        elif choice == "10":
            statistics()

        elif choice == "11":
            save_to_file()
            print("Thank You!")
            break

        else:
            print("Invalid Choice! Try Again.")

# Run Program

if __name__ == "__main__":
    main_menu()