numbers = [-5, -2, 0, 1, 2, 3, 4, 5, 6, -10]

odd = 0
even = 0

for num in numbers:
    if num % 2 == 0:
        even = num
    else:
        odd = num


for num in numbers:
    if num % 2 == 0:
        if even < num:
            even = num
    else:
        if odd < num:
            odd = num

print(f"Odd {odd}")
print(f"Even {even}")
