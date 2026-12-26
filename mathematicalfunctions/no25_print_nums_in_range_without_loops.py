num = int(input("Enter the range you want to print numbers till: "))

i = 0

def loopings(n, i):
    if i <= n:
        print(i, end=" ")
        i += 1
        loopings(n, i)
    else:
        print("Printed it all")
        i = 0

loopings(num, i)
