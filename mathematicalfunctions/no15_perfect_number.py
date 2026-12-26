n = int(input("Enter the integer you wanna find the divisors of: "))

sum = 0

for i in range(1, n):
    if n % i == 0:
        sum += i

print(f"n = {n}, sum = {sum}")
if n == sum:
    print("Number is a perfect number")
else:
    print("Number is not a perfect number")
