import math
num = int(input("Enter the number you want to check: "))


def perfectsquare(number):
    if math.sqrt(number) == int(math.sqrt(number)):
        return True
    else:
        return False
def tensum(num):
    gsum = 0
    for i in str(num):
            gsum += int(i)
    return gsum

for n in range(num+1):
    if perfectsquare(n) and tensum(n) < 10:
        print(n, "YES")
    else:
        print(n, "NO")
        

