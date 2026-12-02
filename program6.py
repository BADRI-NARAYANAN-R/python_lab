import pickle

# Text File
data = input("Enter text: ")
f = open("sample.txt", "w")
f.write(data)
f.close()

f = open("sample.txt", "r")
print("Read Text File Data:", f.read())
f.close()


# Binary File
data = input("\nEnter binary file data: ")

f = open("data.dat", "wb")
pickle.dump(data, f)
f.close()

f = open("data.dat", "rb")
print("Read Binary File Data:", pickle.load(f))
f.close()