import numpy as np

# Numerical Matrix
r = int(input("Enter rows: "))
c = int(input("Enter columns: "))

matrix = []

for i in range(r):
    row = []
    for j in range(c):
        x = int(input("Enter number: "))
        row.append(x)
    matrix.append(row)

a = np.array(matrix)

# String Array
n = int(input("Enter number of strings: "))
words = []

for i in range(n):
    s = input("Enter string: ")
    words.append(s)

b = np.array(words)

print("\nNumerical Matrix:")
print(a)

print("\nString Array:")
print(b)

# 1. First Three Elements
print("\nFirst Three Elements:")
print(a.flat[:3])
print(b[:3])

# 2. Middle Elements
print("\nMiddle Elements:")

# Middle element(s) of Numerical Matrix
if r % 2 == 1 and c % 2 == 1:
    print("Middle element:", a[r//2, c//2])
elif r % 2 == 0 and c % 2 == 1:
    print("Middle column:", a[:, c//2])
elif r % 2 == 1 and c % 2 == 0:
    print("Middle row elements:", a[r//2, :])
else:
    print("Four middle elements:")
    print(a[r//2-1:r//2+1, c//2-1:c//2+1])

# Middle element(s) of String Array
if n % 2 == 1:
    print("Middle string:", b[n//2])
else:
    print("Middle strings:", b[n//2-1:n//2+1])

# 3. Last Two Elements
print("\nLast Two Elements:")
print(a.flat[-2:])
print(b[-2:])

# 4. Reverse Arrays
print("\nReversed Arrays:")
print(a[::-1, ::-1])
print(b[::-1])
