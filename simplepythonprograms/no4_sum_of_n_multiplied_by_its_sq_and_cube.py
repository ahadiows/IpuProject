n = int(input("Enter a number"))

sum = 0

for i in range(1, n+1):
    #print(n**i)
    sum += n**i
print(sum)
