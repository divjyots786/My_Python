#Hybrid inheritance is a combination of two or more types of inheritance within the same class hierarchy. For example, it can combine hierarchical inheritance (multiple children from one parent) and multiple inheritance (one child from multiple parents) together. This is the most complex form of inheritance and often occurs in real-world applications

#Combining hierarchical and multiple inheritance

#base class

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(f"Name: {self.name}, Age: {self.age}")

    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")

# Hierarchical inheritance: Student inherits from Person
class Student(Person):
    def __init__(self, name, age, student_id):
        # Call Person explicitly to avoid MRO conflicts during multiple inheritance
        Person.__init__(self, name, age)  
        self.student_id = student_id

    def study(self):
        print(f"{self.name} is studying (ID: {self.student_id})")
    
# Hierarchical inheritance: Staff inherits from Person
class Staff(Person):
    def __init__(self, name, age, department):
        # Call Person explicitly to avoid MRO conflicts during multiple inheritance
        Person.__init__(self, name, age)  
        self.department = department

    def work(self):
        print(f"{self.name} is working in the {self.department} department")

# Multiple inheritance: TeachingAssistant inherits from both Student and Staff
class TeachingAssistant(Student, Staff):
    def __init__(self, name, age, student_id, department, subject):
        # Initialize both parent classes explicitly
        Student.__init__(self, name, age, student_id)  
        Staff.__init__(self, name, age, department)  
        self.subject = subject

    def assist(self):
        print(f"{self.name} is assisting in the {self.department} department while studying (ID: {self.student_id})")

# Usage
ta = TeachingAssistant("Alice", 22, "S12345", "Computer Science", "Data Structures")

ta.display()  # Output: Name: Alice, Age: 22 (inherited from Person)
ta.study()    # Output: Alice is studying (ID: S12345) (inherited from Student)
ta.work()     # Output: Alice is working in the Computer Science department (inherited from Staff)
ta.assist()   # Output: Alice is assisting in the Computer Science department while studying (ID: S12345) (defined in TeachingAssistant)