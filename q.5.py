class Circle:
    def __init__(self, radius):
        self.radius = radius     # Methods are functions inside a class.

    def area(self):
        return 3.14 * self.radius * self.radius

circle = Circle(7)                    # They can perform calculations using object attributes.

print("Radius:", circle.radius)
print("Area of Circle:", circle.area())