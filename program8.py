
import mysql.connector

# Database Connection
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="student_db"
)

cur = con.cursor()

# Update
roll = int(input("Enter Roll Number to Update: "))
marks = int(input("Enter New Marks: "))

cur.execute(
    "UPDATE student SET marks=%s WHERE roll=%s",
    (marks, roll)
)
con.commit()

if cur.rowcount > 0:
    print("Record Updated Successfully")
else:
    print("Record Not Found")

# Delete
roll = int(input("\nEnter Roll Number to Delete: "))

cur.execute(
    "DELETE FROM student WHERE roll=%s",
    (roll,)
)
con.commit()

if cur.rowcount > 0:
    print("Record Deleted Successfully")
else:
    print("Record Not Found")

# Display
cur.execute("SELECT * FROM student")

print("\nStudent Records:")
for row in cur.fetchall():
    print(row)

con.close()
