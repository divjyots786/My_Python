#In multilevel inheritance, a class inherits from a child class, forming a chain of inheritance. For example, Grandparent -> Parent -> Child. Each class in the chain inherits all the attributes and methods of the classes above it.


class Vehicle:
    def __init__(self,brand):
        self.brand = brand

    def start(self):
        return f"{self.brand} vehicle started."
    
class Car(Vehicle):
    def __init__(self,brand,model):
        super().__init__(brand)  # Call the parent class constructor
        self.model = model

    def drive(self):
        return f"Driving {self.brand} {self.model}."
    
class ElectricCar(Car):
    def __init__(self,brand,model,battery_capacity):
        super().__init__(brand,model)  # Call the parent class constructor
        self.battery_capacity = battery_capacity

    def charge(self):
        return f"Charging {self.brand} {self.model} with {self.battery_capacity} kWh battery."
    

#usage 

tesla = ElectricCar("Tesla","Model S",100)
print(tesla.start())  # Output: Tesla vehicle started. (inherited from Vehicle
print(tesla.drive())  # Output: Driving Tesla Model S. (inherited from Car)
print(tesla.charge())  # Output: Charging Tesla Model S with 100 k