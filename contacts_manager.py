# Contact Management System
# Week 3 Project – Functions & Dictionaries
# Name: Parthiban

print("=" * 50)
print("      CONTACT MANAGEMENT SYSTEM")
print("=" * 50)

contacts = {}
def validate_phone(phone):
    digits = phone.strip()
    if digits.isdigit() and 10 <= len(digits) <= 15:
        return True
    return False
def add_contact():
    name = input("Enter contact name: ").strip()
    if name == "":
        print("Name cannot be empty!")
        return

    if name in contacts:
        print("Contact already exists!")
        return

    phone = input("Enter phone number: ").strip()
    if not validate_phone(phone):
        print("Invalid phone number!")
        return

    contacts[name] = phone
    print(f"✅ Contact '{name}' added successfully!")
def search_contact():
    keyword = input("Enter name to search: ").lower()
    found = False

    for name, phone in contacts.items():
        if keyword in name.lower():
            print(f"👤 {name} → 📞 {phone}")
            found = True

    if not found:
        print("No matching contacts found.")
def display_contacts():
    if not contacts:
        print("No contacts available.")
        return

    print("\n--- ALL CONTACTS ---")
    for name, phone in contacts.items():
        print(f"{name:<20} {phone}")
def delete_contact():
    name = input("Enter contact name to delete: ").strip()

    if name in contacts:
        del contacts[name]
        print(f"❌ Contact '{name}' deleted.")
    else:
        print("Contact not found.")
def menu():
    while True:
        print("\nMENU")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. View All Contacts")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Enter choice (1–5): ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            search_contact()
        elif choice == "3":
            display_contacts()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            print("Thank you for using Contact Manager!")
            break
        else:
            print("Invalid choice! Try again.")
menu()



