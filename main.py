
from contact_manager.models import Contact
from contact_manager.services import ContactService

service = ContactService()

while True:
    print("\n===== CONTACT MANAGEMENT SYSTEM =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            name = input("Enter name: ")
            email = input("Enter email: ")
            phone = input("Enter phone: ")
            address = input("Enter address: ")

            contact = Contact(name, email, phone, address)
            service.add_contact(contact)

        elif choice == "2":
            service.list_contacts()

        elif choice == "3":
            name = input("Enter name to search: ")
            service.search_contact(name)

        elif choice == "4":
            email = input("Enter email to delete: ")
            service.delete_contact(email)

        elif choice == "5":
            print("Thank you for using Contact Manager!")
            break

        else:
            print("Invalid choice! Try again.")

    except ValueError as e:
        print("Error:", e)
