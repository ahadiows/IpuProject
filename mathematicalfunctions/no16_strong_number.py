n = input("Enter the integer you wanna check: ")

givenlist = [int(x) for x in str(n)]
print(givenlist)
gsum = 0

for i in givenlist:
    localsum = 1
    for iteration in range(1, i+1):
        localsum *= iteration
    print(localsum)
    gsum += localsum

print(gsum, n)

if gsum == int(n):
    print("Num is strong")
else:
    print("Num is weak")
