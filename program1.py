
# LIST FUNCTION
def list_operations():
    a = list(map(int, input("Enter list elements: ").split()))

    while True:
        print("\nLIST OPERATIONS")
        print("1. Add")
        print("2. Remove")
        print("3. Update")
        print("4. Display")
        print("5. Back")

        choice = int(input("Enter choice: "))

        if choice == 1:
            a.append(int(input("Enter element: ")))
            print("List:", a)

        elif choice == 2:
            a.remove(int(input("Enter element: ")))
            print("List:", a)

        elif choice == 3:
            old = int(input("Enter old value: "))
            new = int(input("Enter new value: "))
            a[a.index(old)] = new
            print("List:", a)

        elif choice == 4:
            print("List:", a)

        elif choice == 5:
            break

        else:
            print("Invalid Choice")


# TUPLE FUNCTION
def tuple_operations():
    a = tuple(map(int, input("Enter tuple elements: ").split()))

    while True:
        print("\nTUPLE OPERATIONS")
        print("1. Add")
        print("2. Remove")
        print("3. Update")
        print("4. Display")
        print("5. Back")

        choice = int(input("Enter choice: "))
        b = list(a)

        if choice == 1:
            b.append(int(input("Enter element: ")))

        elif choice == 2:
            b.remove(int(input("Enter element: ")))

        elif choice == 3:
            old = int(input("Enter old value: "))
            new = int(input("Enter new value: "))
            b[b.index(old)] = new

        elif choice == 4:
            print("Tuple:", a)
            continue

        elif choice == 5:
            break

        else:
            print("Invalid Choice")
            continue

        a = tuple(b)
        print("Tuple:", a)


# SET FUNCTION
def set_operations():
    s = set(map(int, input("Enter set elements: ").split()))

    while True:
        print("\nSET OPERATIONS")
        print("1. Add")
        print("2. Remove")
        print("3. Update")
        print("4. Display")
        print("5. Back")

        choice = int(input("Enter choice: "))

        if choice == 1:
            s.add(int(input("Enter element: ")))
            print("Set:", s)

        elif choice == 2:
            s.discard(int(input("Enter element: ")))
            print("Set:", s)

        elif choice == 3:
            old = int(input("Enter old value: "))
            new = int(input("Enter new value: "))

            if old in s:
                s.remove(old)
                s.add(new)
                print("Set:", s)
            else:
                print("Element Not Found")

        elif choice == 4:
            print("Set:", s)

        elif choice == 5:
            break

        else:
            print("Invalid Choice")


# DICTIONARY FUNCTION
def dictionary_operations():
    d = {
        "name": input("Enter name: "),
        "dept": input("Enter department: "),
        "mark": input("Enter mark: ")
    }

    while True:
        print("\nDICTIONARY OPERATIONS")
        print("1. Add")
        print("2. Remove")
        print("3. Update")
        print("4. Display")
        print("5. Back")

        choice = int(input("Enter choice: "))

        if choice == 1:
            key = input("Enter key: ")
            value = input("Enter value: ")
            d[key] = value
            print("Dictionary:", d)

        elif choice == 2:
            name = input("Enter name: ")

            if name == d.get("name"):
                d.pop("name")
                print("Dictionary:", d)
            else:
                print("Name Not Found")

        elif choice == 3:
            name = input("Enter name: ")
            mark = input("Enter new mark: ")

            if name == d.get("name"):
                d["mark"] = mark
                print("Dictionary:", d)
            else:
                print("Name Not Found")

        elif choice == 4:
            print("Dictionary:", d)

        elif choice == 5:
            break

        else:
            print("Invalid Choice")


# MAIN MENU
while True:
    print("\nMAIN MENU")
    print("1. List")
    print("2. Tuple")
    print("3. Set")
    print("4. Dictionary")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        list_operations()

    elif choice == 2:
        tuple_operations()

    elif choice == 3:
        set_operations()

    elif choice == 4:
        dictionary_operations()

    elif choice == 5:
        print("Program Exited")
        break

    else:
        print("Invalid Choice")
