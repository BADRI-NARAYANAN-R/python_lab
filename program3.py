# 1. ZeroDivisionError
try:
    print("ZeroDivisionError")
    a = int(input("Enter a number: "))
    b = int(input("Enter another number: "))
    print("Division:", a / b)
except ZeroDivisionError:
    print("Cannot divide by zero")

# 2. ValueError
try:
    print("\nValueError")
    age = int(input("Enter an age: "))
    print("Age:", age)
except ValueError:
    print("Invalid value")

# 3. IndexError
try:
    print("\nIndexError")
    l = [10, 20, 30]
    print(l)
    i = int(input("Enter index: "))
    print("Element:", l[i])
except IndexError:
    print("Index out of range")

#4. KeyError
student = {}
print("\nKeyError")
student["Name"] = input("Enter Student Name: ")
student["Age"] = int(input("Enter Student Age: "))
student["Mark"] = int(input("Enter Student Mark: "))
print(student)
try:
    key = input("Enter key to access: ")
    print("Value:", student[key])
except KeyError:
    print("Key not found")

# 5. FileNotFoundError
try:
    print("\nFileNotFoundError")
    f = open(input("Enter file name: "), "r")
    print(f.read())
    print("File found.")
    f.close()
except FileNotFoundError:
    print("File not found")