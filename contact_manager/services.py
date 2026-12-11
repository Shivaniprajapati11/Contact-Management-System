
from .utils import format_phone

class ContactService:
    def __init__(self):
        self.contacts = {}

    def add_contact(self, contact):
        if contact.email in self.contacts:
            print("Contact already exists!")
        else:
            self.contacts[contact.email] = contact
            print("Contact added successfully!")

    def delete_contact(self, email):
        if email in self.contacts:
            del self.contacts[email]
            print("Contact deleted successfully!")
        else:
            print("Contact not found!")

    def search_contact(self, name):
        for contact in self.contacts.values():
            if name.lower() in contact.name.lower():
                print(contact)
                return
        print("Contact not found!")

    def list_contacts(self):
        if not self.contacts:
            print("No contacts available!")
        else:
            for contact in self.contacts.values():
                print(contact)
                print("------------------")
