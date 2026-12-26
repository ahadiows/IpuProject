n = int(input("Enter the integer you wanna find the divisors of: "))

answerlist = []

for i in range(1, n+1):
    if n % i == 0:
        answerlist.append(i)

print(answerlist)

