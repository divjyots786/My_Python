
class Animal:
    def __init__(self,name,sound):
        self.name = name
        self.sound = sound  
        
    def speak(self):
        return f"{self.name} says {self.sound}"
    

    def info(self):
        return f"I am {self.name}"
    
    # Dog inherits from Animal (single inheritance)

class Dog(Animal):
    def __init__(self,name,breed):
        super().__init__(name,"Woof")  # Call the parent class constructor
        self.breed = breed
    
    def fetch(self):
        return f"{self.name}  fetches the ball!"
    
dog = Dog("Buddy","Golden Retriever")
print(dog.speak())  # Output: Buddy says Woof (inherited method from Animal)
print(dog.fetch())  # Output: Buddy  fetches the ball!
print(dog.info())   # Output: I am Buddy
print(dog.breed)  # Output: Golden Retriever