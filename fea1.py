class Student:
    def __init__(self):
        self.id=1
        self.marks=87
        if self.marks>=35:
            print("Student has passed")
        else:
            print("Student has failed")    
s=Student()  
print(s.id,s.marks)        