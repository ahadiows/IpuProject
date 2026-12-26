n = int(input("Enter your number: "))

if n == 1:
    print("Smallest divisor is 1")
    exit()

for i in range(2, n+1):
    if n % i == 0:
        print(f"The smallest divisor is {i}")
        exit()

