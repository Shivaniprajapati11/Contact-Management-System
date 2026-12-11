
from .utils import validate_email

class Contact:
    def __init__(self, name, email, phone, address):

        if not name.strip():
            raise ValueError("Name cannot be empty")

        if not validate_email(email):
            raise ValueError("Invalid email address")

        if len(phone) != 10 or not phone.isdigit():
            raise ValueError("Phone must contain 10 digits")

        self.name = name
        self.email = email
        self.phone = phone
        self.address = address

    def __str__(self):
        return (
            f"Name: {self.name}\n"
            f"Email: {self.email}\n"
            f"Phone: {self.phone}\n"
            f"Address: {self.address}"
        )
