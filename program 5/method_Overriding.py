#method_Overriding
class Shape:
    def area(self):
        print("Area of a shape")

class Circle(Shape):
    def area(self):
        super().area()
        radius = float(input("Enter radius: "))
        print("Area of Circle =", 3.14 * radius * radius)

class Rectangle(Shape):
    def area(self):
        length = float(input("Enter length: "))
        breadth = float(input("Enter breadth: "))
        print("Area of Rectangle =", length * breadth)

class Triangle(Shape):
    def area(self):
        base = float(input("Enter base: "))
        height = float(input("Enter height: "))
        print("Area of Triangle =", 0.5 * base * height)

# Creating objects

c = Circle()
r = Rectangle()
t = Triangle()

# Calling methods
c.area()
r.area()
t.area()
