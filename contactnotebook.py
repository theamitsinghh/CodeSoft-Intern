class Contact:
    """
    A class to represent a single contact.
    Each contact has a store name, phone number, email, and address.
    """
    def __init__(self, store_name, phone_number, email, address):
        self.store_name = store_name
        self.phone_number = phone_number
        self.email = email
        self.address = address

class ContactBook:
    """
    A class to manage a collection of Contact objects.
    This class handles all the core functionalities of the contact book.
    """
    def __init__(self):
        self.contacts = []

    def add_contact(self, contact):
        """Adds a new contact to the contact book."""
        self.contacts.append(contact)
        print(f"\nContact for '{contact.store_name}' added successfully!")

    def view_contacts(self):
        """Displays a summary of all saved contacts."""
        if not self.contacts:
            print("\nℹThe contact book is empty.")
            return
        
        print("\n--- 📖 Contact List ---")
        for i, contact in enumerate(self.contacts, 1):
            print(f"{i}. Store Name: {contact.store_name}, Phone: {contact.phone_number}")
        print("----------------------\n")

    def search_contact(self, query):
        """Searches for contacts by store name or phone number."""
        results = [
            contact for contact in self.contacts
            if query.lower() in contact.store_name.lower() or query in contact.phone_number
        ]
        
        if not results:
            print(f"\nNo contacts found matching '{query}'.")
            return
        
        print(f"\n--- 🔍 Search Results for '{query}' ---")
        for contact in results:
            print(f"   Store Name: {contact.store_name}")
            print(f"   Phone: {contact.phone_number}")
            print(f"   Email: {contact.email}")
            print(f"   Address: {contact.address}")
            print("-" * 20)
        print()

    def update_contact(self, name):
        """Finds a contact by name and allows updating its details."""
        contact_to_update = None
        for contact in self.contacts:
            if contact.store_name.lower() == name.lower():
                contact_to_update = contact
                break
        
        if contact_to_update is None:
            print(f"\n❌ No contact found with the name '{name}'.")
            return

        print(f"\nUpdating contact: {contact_to_update.store_name} (Press Enter to keep current value)")
        
        new_phone = input(f"   Enter new phone number ({contact_to_update.phone_number}): ")
        new_email = input(f"   Enter new email ({contact_to_update.email}): ")
        new_address = input(f"   Enter new address ({contact_to_update.address}): ")

        if new_phone:
            contact_to_update.phone_number = new_phone
        if new_email:
            contact_to_update.email = new_email
        if new_address:
            contact_to_update.address = new_address

        print(f"\nContact for '{contact_to_update.store_name}' updated successfully!")

    def delete_contact(self, name):
        """Finds a contact by name and deletes it."""
        contact_to_delete = None
        for contact in self.contacts:
            if contact.store_name.lower() == name.lower():
                contact_to_delete = contact
                break

        if contact_to_delete is None:
            print(f"\nNo contact found with the name '{name}'.")
            return
        
        self.contacts.remove(contact_to_delete)
        print(f"\nContact for '{contact_to_delete.store_name}' has been deleted.")

def main():
    """
    The main function to run the user interface of the contact book.
    """
    contact_book = ContactBook()

    while True:
        print("\n===== 📇 Contact Book Menu =====")
        print("1. Add New Contact")
        print("2. View All Contacts")
        print("3. Search for a Contact")
        print("4. Update a Contact")
        print("5. Delete a Contact")
        print("6. Exit")
        print("================================")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            print("\nPlease enter the details for the new contact:")
            store_name = input("Store Name: ")
            phone_number = input("Phone Number: ")
            email = input("Email: ")
            address = input("Address: ")
            new_contact = Contact(store_name, phone_number, email, address)
            contact_book.add_contact(new_contact)

        elif choice == '2':
            contact_book.view_contacts()

        elif choice == '3':
            query = input("Enter the name or phone number to search for: ")
            contact_book.search_contact(query)

        elif choice == '4':
            name = input("Enter the store name of the contact you want to update: ")
            contact_book.update_contact(name)

        elif choice == '5':
            name = input("Enter the store name of the contact you want to delete: ")
            contact_book.delete_contact(name)

        elif choice == '6':
            print("\n Exiting the Contact Book. Goodbye!")
            break

        else:
            print("\n Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()