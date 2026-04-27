class Record:
    def __init__(self, record_id, name, age, department):
        self.record_id = record_id
        self.name = name
        self.age = age
        self.department = department

    def to_dict(self):
        return {
            "record_id": self.record_id,
            "name": self.name,
            "age": self.age,
            "department": self.department
        }