from abc import ABC, abstractmethod

#abstract class

class Shape(ABC):
    def __init__(self,color="black"):
        self.color = color #Abstract class CAN have regular methods and attributes

    @abstractmethod
    def area(self):
        """Calculate the area of the shape"""
        pass

    @abstractmethod
    def perimeter(self):
        """Calculate the perimeter of the shape"""
        pass
# Concrete Method (regular method with implementation) in the abstract class

    def describe(self):
        return f"I am a {self.color} {self.__class__.__name__}."
    
#trying to instantiate the abstract class will raise an Typeerror
#shape = Shape()  # This will raise TypeError: Can't instantiate abstract class Shape with abstract methods area, perimeter

#Concrete class Circle inherits from Shape and implements the abstract methods
class Circle(Shape):
    def __init__(self,radius,color="red"):
        super().__init__(color)
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

    def perimeter(self):
        return 2 * 3.14 * self.radius
    

class Rectangle(Shape):
    def __init__(self,width,height,color="blue"):
        super().__init__(color)
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)           
    

#USage
circle= Circle(5,"red")
rect= Rectangle(4,6,"blue")

print(circle.describe()) # I am a red circle
print(f"Area: {circle.area():.2f}")  # Area:78.54
print(f"Perimeter: {circle.perimeter():.2f}") #Perimeter: 31.42

print(rect.describe())  # I am blue rectangle
print(f"Area: {rect.area()}") # Area:24
print(f"Perimeter: {rect.perimeter()}") #perimeter:20