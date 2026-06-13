class Rectangle:
    def __init__(self, length, width):    # A method is a function inside a class.
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width
# It can perform operations using object attributes.
rect = Rectangle(10, 5)

print("Length:", rect.length)
print("Width:", rect.width)
print("Area of Rectangle:", rect.area())