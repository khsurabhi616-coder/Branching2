class BankAccount:
    def __init__(self, name, dob, no):
        print("Object is created");   
        self.name = name;   
        self.dob = dob;   
        self.contact = no;   
b2 = BankAccount("john", "10-10-2000", 2341562712);
print("Address of object with Param",b2)