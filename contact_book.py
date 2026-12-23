"""
Problem: Mini Contact Book
Build a menu-driven contact book using a dictionary and functions to:
1. Add or update a contact.
2. Search for a contact by name.
3. Delete an existing contact.
4. View all saved contacts.
5. Exit the program.
"""

contacts = {}


def add_contact():
    name = input("Enter name: ").lower().strip()
    phone = input("Enter phone: ").strip()
    contacts[name] = phone
    print("Contact saved!")


def search_contact():
    search_name = input("Enter name to search: ").lower().strip()
    if search_name in contacts:
        print(f"{search_name}: {contacts[search_name]}")
    else:
        print("Contact not found!")


def delete_contact():
    delete_name = input("Enter name to delete: ").lower().strip()
    if delete_name in contacts:
        contacts.pop(delete_name)
        print("Contact deleted!")
    else:
        print("Contact doesn't exist!")


def view_contacts():
    if len(contacts) == 0:
        print("No contacts saved yet.")
    else:
        for name, phone in contacts.items():
            print(f"{name}: {phone}")


while True:
    print("\nMini Contact Book:")
    print("1. Add contact\n2. Search contact\n3. Delete contact\n4. View contacts\n5. Exit")
    choice = input("Enter your choice (1-5): ").strip()

    if choice == "1":
        add_contact()
    elif choice == "2":
        search_contact()
    elif choice == "3":
        delete_contact()
    elif choice == "4":
        view_contacts()
    elif choice == "5":
        print("Exiting...")
        break
    else:
        print("Enter a number from 1-5.")
      
