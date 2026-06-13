class Car:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price   # A class can create multiple objects.
# Each object can have its own data.

car1 = Car("Toyota", "Fortuner", 4500000)
car2 = Car("Hyundai", "Creta", 1800000)

print("Car 1 Details")
print("Brand:", car1.brand)
print("Model:", car1.model)
print("Price:", car1.price)

print("\nCar 2 Details")
print("Brand:", car2.brand)
print("Model:", car2.model)
print("Price:", car2.price)

