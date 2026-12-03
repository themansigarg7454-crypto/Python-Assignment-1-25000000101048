# Q42. Demonstrate the use of the id() function for different variables.

a = 10
b = 10
c = "Python"
d = [1, 2, 3]
e = [1, 2, 3]

print("id of a:", id(a))
print("id of b:", id(b))
print("id of c:", id(c))
print("id of d:", id(d))
print("id of e:", id(e))
print("a and b are the same object:", id(a) == id(b))
print("d and e are the same object:", id(d) == id(e))
