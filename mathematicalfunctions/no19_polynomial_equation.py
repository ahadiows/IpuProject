n = input("Enter the coefficients, separated by spaces(only one space, so that i dont have to do error handling, pls): ")
sepn = n.split(" ")

for i in sepn:
    print(f"{i}x^{len(sepn)-sepn.index(i)}", end = " + ")
