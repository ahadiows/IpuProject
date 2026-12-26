inp = "the chicken caesar but does the chicken understand her does the chicken tender"

vowels = {"a", "e", "i", "o", "u"}

lis = list(inp)
count = 0

for l in lis:
	if l in vowels:
		count += 1

print(count)
