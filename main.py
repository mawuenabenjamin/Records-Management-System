from records import Record
from utils import add_record, view_records, search_record, delete_record, update_record

def menu():
    while True:
        print("\n===== RECORD MANAGEMENT SYSTEM =====")
        print("1. Add Record")
        print("2. View Records")
        print("3. Search Record")
        print("4. Update Record")
        print("5. Delete Record")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            rid = input("ID: ")
            name = input("Name: ")
            age = input("Age: ")
            dept = input("Department: ")

            record = Record(rid, name, age, dept)
            add_record(record.to_dict())

        elif choice == "2":
            view_records()

        elif choice == "3":
            rid = input("Enter ID to search: ")
            search_record(rid)

        elif choice == "4":
            rid = input("ID: ")
            name = input("New Name: ")
            age = input("New Age: ")
            dept = input("New Department: ")
            update_record(rid, name, age, dept)

        elif choice == "5":
            rid = input("Enter ID to delete: ")
            delete_record(rid)

        elif choice == "6":
            print("Exiting system...")
            break

        else:
            print("Invalid option!")

menu()