import mysql.connector

# Database Connection
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password=""
)

cur = con.cursor()

# Create Database
cur.execute("CREATE DATABASE IF NOT EXISTS student_db")
cur.execute("USE student_db")

# Create Table
cur.execute("""
CREATE TABLE IF NOT EXISTS student(
    roll INT PRIMARY KEY,
    name VARCHAR(50),
    marks INT
)
""")

while True:
    print("\n1. Insert")
    print("2. Select")
    print("3. Exit")

    choice = int(input("\nEnter your choice: "))

    if choice == 1:
        n = int(input("Enter number of students: "))

        for i in range(1, n+1):
            print("\nStudent:",i)
            roll = int(input("Enter Roll Number: "))
            name = input("Enter Name: ")
            marks = int(input("Enter Marks: "))

            cur.execute(
                "INSERT INTO student VALUES (%s,%s,%s)",
                (roll, name, marks)
            )

        con.commit()
        print("Record Inserted Successfully")

    elif choice == 2:
        cur.execute("SELECT * FROM student")

        print("\nStudent Records:")
        for row in cur.fetchall():
            print(row)

    elif choice == 3:
        print("Program Exit")
        break

    else:
        print("Invalid Choice")

con.close()