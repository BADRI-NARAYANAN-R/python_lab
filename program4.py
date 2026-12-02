class Student:
    def get_student(self):
        self.name = input("Enter Name: ")
        self.roll = int(input("Enter Roll Number: "))

class Marks:
    def get_marks(self):
        self.m1 = int(input("Enter python Mark: "))
        self.m2 = int(input("Enter java Mark: "))
        self.m3 = int(input("Enter c++ Mark: "))

class Grade(Student, Marks):
    def display(self):
        total = self.m1 + self.m2 + self.m3
        avg = total / 3

        if avg >= 90:
            grade = "A"
        elif avg >= 75:
            grade = "B"
        elif avg >= 50:
            grade = "C"
        else:
            grade = "Fail"

        print("\n--- Student Details ---")
        print("Name:", self.name)
        print("Roll Number:", self.roll)
        print("Total:", total)
        print("Average:", avg)
        print("Grade:", grade)

obj = Grade()
obj.get_student()
obj.get_marks()
obj.display()