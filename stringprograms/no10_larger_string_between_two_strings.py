s1 = "Hello, World! abc abc bca dbca"
s2 = "Hello everyone, how are you, fine thank you"

c1 = 0
c2 = 0

for i in s1:
    c1 += 1
for i in s2:
    c2 += 1


if c1 > c2:
    print("The first string is bigger")
else:
     print("The second string is bigger")

