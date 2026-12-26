m1 = int(input("Enter the mass of the first body: "))
m2 = int(input("Enter the mass of the second body: "))
G = 0.00000000006674
radius = int(input("Enter the distance between the center of the objects: "))

F = (G*m1*m2)/(radius*radius)

print(f"The gravitational force between the two objects is: {F}")
