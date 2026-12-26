n = int(input("Enter the number you wanna find the factorial of"))
if n < 0:
    print("Negative numbers dont have factorials")
    exit()
i = n -1
def factorial(n, i):
    n *= i
    i -= 1
    if i == 0:
        print(n)
    else:
        factorial(n, i)
    print(n, i)

factorial(n, i)
