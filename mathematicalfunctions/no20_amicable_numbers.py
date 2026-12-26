n1 = int(input("Enter the first number: "))
n2 = int(input("Enter the second number: "))

sum1 = 0
sum2 = 0

for i in range(1, n1):
    if n1 % i == 0:
        sum1 += i

for i in range(1, n2):
    if n2 % i == 0:
        sum2 += i


if sum1 == n2 and sum2 == n1:
    print("The numbers are amicable")
else:
    print("The numbers aren't amicable")
