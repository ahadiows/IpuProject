import math

a = float(input("Enter the value of first side"))
b = float(input("Enter the value of second side"))
c = float(input("Enter the value of third side"))

S = (a+b+c)/2

A = math.sqrt(S*(S-a)*(S-b)*(S-c))

print(A)
