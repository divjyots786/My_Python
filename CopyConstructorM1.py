class Student:
    def __init__(self,name="None",age="none", grade="None",other="None"):
       if other is not None:
            self.name= other.name
            self.age=other.age
            self.grade=other.grade
       else:
           #normal constructor
            self.name=name    
            self.age=age
            self.grade=grade

def display(self):
    print(f"Name: {self.name}, Age: {self.age}, Grade: {self.grade}")

s1 = Student("Rahul", 20, "A")
s2 = Student(other=s1)  # Copy constructor

s1.display()  # Output: Name: Rahul, Age: 20, Grade: A
s2.display()  # Output: Name: Rahul, Age: 20, Grade:

s2.name = "Riya"
s1.display()  # Output: Name: Rahul, Age: 20, Grade: A
s2.display()  # Output: Name: Bob , Age: 20, Grade

