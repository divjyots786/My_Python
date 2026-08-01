import math

#parent class
class Shape:
    def __init__(self,name):
        self.name = name
    
    def display(self):
        print(f"shape: {self.name}")

    def area(self):
        pass  # Abstract method, to be implemented by subclasses

#Child class 1

class Circle(Shape):
    def __init__(self,radius):
        super().__init__("Circle")  # Call the parent class constructor
        self.radius = radius
    
    def area(self):
        return math.pi * self.radius **2
    
#child class 2
class Rectangle(Shape):
    def __init__(self,width,height):
        super().__init__("Rectangle")  # Call the parent class constructor
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
#child class 3
class Triangle(Shape):
    def __init__(self,base,height):
        super().__init__("Triangle")  # Call the parent class constructor   
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height
    
#all three inherit from Shape class and implement their own area method
c = Circle(5)
r= Rectangle(4,6)
t = Triangle(3,8)

c.display()  # Output: shape: Circle (inherited from Shape)
r.display()  # Output: shape: Rectangle (inherited from Shape)
t.display()  # Output: shape: Triangle (inherited from Shape)   

print(f"Circle Area: {c.area():.2f}")  # Output: Circle Area: 78.54
print(f"Rectangle Area: {r.area():.2f}")  # Output: Rectangle Area: 24.00
print(f"Triangle Area: {t.area():.2f}")  # Output: Triangle Area: 12.00