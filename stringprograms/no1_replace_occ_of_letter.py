givenstring = "Hello, World! abc abc bca dbca"

fl = []

for i in givenstring:
    if i != "a":
        fl.append(i)
    else:
        fl.append("$")

fs = "".join(fl)
print(fs)
