givenstring = "abcdefghijklmnopqrstuvwxyz"
n = 7
m = 0
finalstring = []
for i in givenstring:
    if m != n:
        finalstring.append(i)
    m += 1

print(str(finalstring))
