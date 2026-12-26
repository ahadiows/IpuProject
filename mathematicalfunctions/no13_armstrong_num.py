n = input("Enter the number you want to check: ")

sum = 0

for num in n:
    sum += int(num)**len(n)
    #:print(sum)

if sum == int(n):
    print("Number is an armstrong number.")
else:
    print("Number is not an armstrong number.")

