
import json
import os

FILE_NAME = "contacts.json"


class ContactBook:

    # Load contacts from JSON file
    def __init__(self):
        self.contacts = self.load_contacts()

    # Read saved contacts
    def load_contacts(self):
        if not os.path.exists(FILE_NAME):
            return []

        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []

    # Save contacts into JSON file
    def save_contacts(self):
        with open(FILE_NAME, "w") as file:
            json.dump(self.contacts, file, indent=4)

    # Add new contact
    def add_contact(self, name, phone, email, address):
        if not name.strip() or not phone.strip():
            return False, "Name and phone are required."

        if any(c["phone"] == phone.strip() for c in self.contacts):
            return False, "Phone number already exists."

        contact = {
            "name": name.strip(),
            "phone": phone.strip(),
            "email": email.strip(),
            "address": address.strip()
        }

        self.contacts.append(contact)
        self.save_contacts()
        return True, "Contact added successfully!"

    # View all contacts alphabetically
    def view_contacts(self):
        return sorted(
            self.contacts,
            key=lambda c: c["name"].lower()
        )

    # Search contact by name or phone
    def search_contact(self, keyword):
        keyword = keyword.lower().strip()

        return [
            c for c in self.contacts
            if keyword in c["name"].lower()
            or keyword in c["phone"].lower()
        ]

    # Update existing contact
    def update_contact(self, old_phone, name, phone, email, address):
        if not name.strip() or not phone.strip():
            return False, "Name and phone are required."

        for contact in self.contacts:
            if contact["phone"] == old_phone:
                if any(
                    c["phone"] == phone.strip() and c is not contact
                    for c in self.contacts
                ):
                    return False, "Phone number already exists."

                contact.update({
                    "name": name.strip(),
                    "phone": phone.strip(),
                    "email": email.strip(),
                    "address": address.strip()
                })

                self.save_contacts()
                return True, "Contact updated successfully!"

        return False, "Contact not found."

    # Delete contact
    def delete_contact(self, phone):
        for contact in self.contacts:
            if contact["phone"] == phone:
                self.contacts.remove(contact)
                self.save_contacts()
                return True, "Contact deleted successfully!"

        return False, "Contact not found."


# Run backend directly for basic testing
if __name__ == "__main__":
    book = ContactBook()
    print("Contact Book Backend Ready!")
    print("Total Contacts:", len(book.view_contacts()))
