# Q48. Demonstrate print() with multiple variables and formatted output.

name = "Amit"
age = 19
percentage = 85.456

print(name, age, percentage)
print(name, age, percentage, sep=" | ")
print(f"{name} is {age} years old.")
print(f"Percentage: {percentage:.2f}")
print("Name: {}, Age: {}".format(name, age))
