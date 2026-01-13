class attendance:
    def __init__(self):
        self.list_of_students ={}
    def register(self, name):
        if name in self.list_of_students:
            return f"student {name} already exist cannot be registered!"
        else:
            self.list_of_students[name]="registered"
            return f"{name} registered successfully"
    def del_record(self,name):
        if name in self.list_of_students:
            self.list_of_students.pop(name)
            return f"{name} was deleted successfully"
        else:
            return f"{name} does not exist in this record"
    def search_candidate(self, name):
        if name in self.list_of_students:
            return f"{name}  has been registered"
        else:
            return f"{name} has not been registered "

classAttendance = attendance()
print(classAttendance.register("morgakj"))
print(classAttendance.register("yusuf "))
print(classAttendance.register("justice"))
print(classAttendance.register("jay"))
print(classAttendance.del_record("justice"))
print(classAttendance.search_candidate("jay"))
print(classAttendance.__dict__)

