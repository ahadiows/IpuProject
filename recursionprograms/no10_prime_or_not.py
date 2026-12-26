num = int(input("Enter the number you want to check"))
i = 2


def foo(num, i):
	if num % i == 0:
		print(f"The number {num} is composite.")
		#break
	else:
		if num-1 > i:
			i += 1
			foo(num, i)
		else:
			print(f"The number {num} is prime")

foo(num, i)
