import matplotlib.pyplot as plt

n = int(input("Enter number of students: "))

names = []
marks = []

for i in range(1,n+1):
    print("student:", i)
    name = input("Enter student name: ")
    mark = int(input("Enter student mark: "))

    names.append(name)
    marks.append(mark)

# 1. Line Graph
plt.plot(names, marks, marker='o')
plt.title("Student Marks - Line Graph")
plt.xlabel("Student Names")
plt.ylabel("Marks")
plt.show()

# 2. Bar Chart with Different Colors
colors = ['red', 'blue', 'green', 'orange', 'purple',
          'yellow', 'pink', 'cyan', 'brown', 'gray']

plt.bar(names, marks, color=colors[:n])
plt.title("Student Marks - Bar Chart")
plt.xlabel("Student Names")
plt.ylabel("Marks")
plt.show()

# 3. Pie Chart
plt.pie(marks, labels=names, autopct='%1.1f%%')
plt.title("Student Marks - Pie Chart")
plt.show()

# 4. Scatter Plot
plt.scatter(names, marks, color='red')
plt.title("Student Marks - Scatter Plot")
plt.xlabel("Student Names")
plt.ylabel("Marks")
plt.show()
