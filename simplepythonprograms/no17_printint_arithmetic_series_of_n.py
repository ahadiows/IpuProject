n = int(input("Enter the number: "))

nstr = ""
endstr = ""

for i in range(n):
    #print(iteration)
    nstr = ''.join(f"{i} + ")
    endstr += nstr
print(f"{endstr}{n}")
