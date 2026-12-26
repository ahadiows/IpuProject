n = int(input("Enter the given range you want to check: "))

for num in range(n+1):
    if num % 7 == 0 and num % 5 == 0:
        print(num, end = " ")
