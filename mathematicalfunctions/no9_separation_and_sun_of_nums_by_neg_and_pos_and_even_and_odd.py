numbers = [-5, -2, 0, 1, 2, 3, 4, 5, 6, -10]

negnums = 0
posoddnums = 0
posevennums = 0

for n in numbers:
    if n < 0:
        negnums += n
    else:
        if n % 2 == 0:
            posevennums += n
        else:
            posoddnums += n

print(f" The sum of negative nums is {negnums}, the sum of even positive nums is {posevennums}, the sum of odd positive nums is {posoddnums}")

