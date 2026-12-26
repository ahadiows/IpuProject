n = input("Enter a number")

numlist = [] 
for num in n:
    numlist.append(num)
print(numlist)
    
numlist.reverse()
print(numlist)

for i in numlist:
    print(i, end='')
print("")
