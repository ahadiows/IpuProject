num = 124

con = True
def eo(n):
    con = True
    if n >= 0:
        if n == 0:
            print("Even")
            con = False
        elif n == 1:
            print("Odd")
            con = False
        if con == True:
            n -= 2
            eo(n)
    else:
        n *= -1
        eo(n)

eo(num)

