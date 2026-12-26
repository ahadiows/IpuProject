n = float(input("Enter a number to have its table printed: "))
m = int(input("How many numbers long do you want the multiplication table? "))

for i in range(m+1):
    print(f"{n} x {i} = {n*i}")
