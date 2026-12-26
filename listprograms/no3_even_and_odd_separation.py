numbers = [-5, -2, 0, 1, 2, 3, 4, 5, 6, -10]

oddlist = []
evenlist = []

for n in numbers:
    if n % 2 == 0:
        evenlist.append(n)
    else:
        oddlist.append(n)

print(f"Even list = {evenlist}")
print(f"odd list = {oddlist}")

