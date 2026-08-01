class Student:
    def __init__(self,name,age=18,marks="N/A"):
            self.name=name
            self.age=age
            self.marks=marks

s1 = Student("rahul",20,"A")
s2 = Student("Siya")

print(f"s1: Name: {s1.name}, Age: {s1.age}, Marks: {s1.marks}")
print(f"s2: Name: {s2.name}, Age: {s2.age}, Marks: {s2.marks}")
