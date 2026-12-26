inp = input("Enter the value you want as input")
#l = list(inp)
ints = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]
ni = 0
ns = 0

for i in inp:
    if i in ints:
        ni += 1
    else:
        ns += 1


print(ni, "ints")
print(ns, "str")

