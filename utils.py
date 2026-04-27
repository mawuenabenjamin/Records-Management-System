from storage import load_data, save_data

def add_record(record):
    data = load_data()
    data.append(record)
    save_data(data)
    print(" Record added successfully!")

def view_records():
    data = load_data()
    if not data:
        print("No records found.")
        return

    for r in data:
        print(r)

def search_record(record_id):
    data = load_data()
    for r in data:
        if r["record_id"] == record_id:
            print("Found:", r)
            return
    print("Record not found.")

def delete_record(record_id):
    data = load_data()
    new_data = [r for r in data if r["record_id"] != record_id]
    save_data(new_data)
    print(" Record deleted!")

def update_record(record_id, new_name, new_age, new_department):
    data = load_data()

    for r in data:
        if r["record_id"] == record_id:
            r["name"] = new_name
            r["age"] = new_age
            r["department"] = new_department
            save_data(data)
            print(" Record updated!")
            return

    print("Record not found.")