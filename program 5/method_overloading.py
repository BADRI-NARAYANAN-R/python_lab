#method overloading
class Area:

    def calculate(self, *args):

        if len(args) == 1:
            radius = args[0]
            area = 3.14 * radius * radius
            print("Area of Circle =", area)

        elif len(args) == 2:
            length = args[0]
            breadth = args[1]
            area = length * breadth
            print("Area of Rectangle =", area)

        elif len(args) == 3:
            base = args[0]
            height = args[1]
            side = args[2]
            area = 0.5 * base * height
            print("Area of Triangle =", area)

        else:
            print("Invalid number of arguments")


obj = Area()

while True:

    print("\n1. Circle")
    print("2. Rectangle")
    print("3. Triangle")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        r = float(input("Enter radius: "))
        obj.calculate(r)

    elif choice == 2:
        l = float(input("Enter length: "))
        b = float(input("Enter breadth: "))
        obj.calculate(l, b)

    elif choice == 3:
        base = float(input("Enter base: "))
        height = float(input("Enter height: "))
        side = float(input("Enter side: "))
        obj.calculate(base, height, side)

    elif choice == 4:
        print("Program Exited")
        break

    else:
        print("Invalid Choice")
