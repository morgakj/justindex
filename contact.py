class contactList:
    def __init__(self):
        self.list_of_contacts ={}
    
    def add_contact(self, name, number):
        if name in self.list_of_contacts:
            return f"{name} already exist"
        else:
            self.list_of_contacts[name]= number
            return f"{name}  was added successfully"
    def del_contact(self,name):
        if name in self.list_of_contacts:
            self.list_of_contacts.pop(name)
            return f"{name} was deleted successfully"
        else:
            return f"{name} does not exist"

    def search_contact(self ,name):
        if name in self.list_of_contacts:
            return f"{name}"
        else:
            return f"{name} not found"
Contact = contactList()
print(Contact.add_contact("justice","07011111234"))
print(Contact.add_contact("yusuf","090123456"))
print(Contact.add_contact("morgak", "08123455667"))
print(Contact.search_contact("just"))
#print(Contact.del_contact("morgak"))
print(Contact. __dict__)

