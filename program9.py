
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Student Details")
root.geometry("400x450")

# Heading
tk.Label(root, text="STUDENT DETAILS",
         font=("Arial", 18, "bold")).pack(pady=15)

frame = tk.Frame(root)
frame.pack(pady=10)

# Name
tk.Label(frame, text="Enter Name:",
         width=15, anchor="w").grid(row=0, column=0, pady=8)

name = tk.Entry(frame, width=22)
name.grid(row=0, column=1, pady=8)

# Gender
tk.Label(frame, text="Gender:",
         width=15, anchor="w").grid(row=1, column=0, pady=8)

gender = tk.StringVar(value="Male")

tk.Radiobutton(frame, text="Male",
               variable=gender, value="Male").grid(row=1, column=1, sticky="w")

tk.Radiobutton(frame, text="Female",
               variable=gender, value="Female").grid(row=2, column=1, sticky="w")

# Multiple Course Selection
tk.Label(frame, text="Select Courses:",
         width=15, anchor="w").grid(row=3, column=0, pady=8)

python = tk.IntVar()
java = tk.IntVar()
c = tk.IntVar()
cpp = tk.IntVar()

tk.Checkbutton(frame, text="Python",
               variable=python).grid(row=3, column=1, sticky="w")

tk.Checkbutton(frame, text="Java",
               variable=java).grid(row=4, column=1, sticky="w")

tk.Checkbutton(frame, text="C",
               variable=c).grid(row=5, column=1, sticky="w")

tk.Checkbutton(frame, text="C++",
               variable=cpp).grid(row=6, column=1, sticky="w")

# Submit Button
def show():
    courses = []

    if python.get():
        courses.append("Python")
    if java.get():
        courses.append("Java")
    if c.get():
        courses.append("C")
    if cpp.get():
        courses.append("C++")

    messagebox.showinfo(
        "Student Details",
        "Name: " + name.get() +
        "\nGender: " + gender.get() +
        "\nCourses: " + ", ".join(courses)
    )

tk.Button(root, text="SUBMIT", width=15,
          command=show).pack(pady=20)

root.mainloop()
