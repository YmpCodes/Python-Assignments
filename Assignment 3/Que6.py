from sys import getsizeof

x=input("Enter a value:")

print("Data type:" , type(x))
print("Memory address:",id(x))
print("Size in bytes:",getsizeof())
