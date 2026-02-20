contacts = {}
def add_contact():
    name = input("Enter Name: ")
    while True:
       Phone_no=input("Enter your 10 digit phone number:")
       if Phone_no.isdigit() and len(Phone_no)==10:
          break
       else:
          print("invalid Phone number")
    while True:
       Email=input("Enter email:")
       if Email.endswith("@gmail.com"):
          break
       else:
          print("Invaid mail")
       address = input("Enter Address: ")
    contacts[name] = {
        "phone": phone,
        "email": email,
        "address": address
    }
    print("Contact added successfully!")
def view_contacts():
    if not contacts:
        print("No contacts found.")
        return
    for name, details in contacts.items():
        print("\n----------------------")
        print("Name:", name)
        print("Phone:", details["phone"])
        print("Email:", details["email"])
        print("Address:", details["address"])
def search_contact():
    name = input("Enter name to search: ")
    if name in contacts:
        details = contacts[name]
        print("\nContact Found:")
        print("Name:", name)
        print("Phone:", details["phone"])
        print("Email:", details["email"])
        print("Address:", details["address"])
    else:
        print("Contact not found.")
def update_contact():
    name = input("Enter name to update: ")
    if name not in contacts:
        print("Contact not found.")
        return
    print("Press Enter to keep old value.")
    phone = input("New Phone: ")
    email = input("New Email: ")
    address = input("New Address: ")
    if phone:
        contacts[name]["phone"] = phone
    if email:
        contacts[name]["email"] = email
    if address:
        contacts[name]["address"] = address
    print("Contact updated successfully.")
def delete_contact():
    name = input("Enter name to delete: ")

    if name in contacts:
        confirm = input("Are you sure? (yes/no): ")
   onfirm.lower() == "yes":
            del contacts[name]
            print("Contact deleted successfully.")
        else:
            print("Deletion cancelled.")
    else:     if c
        print("Contact not found.")
while True:
    print(" CONTACT BOOK ")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        update_contact()
    elif choice == "5":
        delete_contact()
    elif choice == "6":
        print("Exiting Contact Book...")
        break
    else:
        print("Invalid choice! Please try again.")
