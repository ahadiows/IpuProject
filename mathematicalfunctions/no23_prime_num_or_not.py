num = int(input("Enter the number you want to check"))

for i in range(2, num):
	if num % i == 0:
		print(f"The number {num} is composite.")
		break
else:
	print(f"The number {num} is prime")


