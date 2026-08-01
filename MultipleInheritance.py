class Father:
    def __init__(self):
        self.father_name = "Robert"

    def skills(self):
        return "Gardening, Programming"     
class Mother:
    def __init__(self):
        self.mother_name = "Linda"

    def talents(self):
        return "Cooking, Art"
    
#child inherits from both Father and Mother (multiple inheritance)
class Child(Father, Mother):
    def __init__(self):
        Father.__init__(self) #initialize the Father class
        Mother.__init__(self) #initialize the Mother class
        self.child_name = "Tommy"

    def show(self):
        print(f"Father: {self.father_name}") 
        print(f"Mother: {self.mother_name}")
        print(f"Child: {self.child_name}")
        print(f"Father's Skills: {self.skills()}")  
        print(f"Mother's Talents: {self.talents()}")
    
child = Child()
child.show()

#check MRO (Method Resolution Order)

print(Child.__mro__)  # Output: (<class '__main__.Child'>, <class '__main__.Father'>, <class '__main__.Mother'>, <class 'object'>)