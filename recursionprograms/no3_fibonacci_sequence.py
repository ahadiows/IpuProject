flist = [0, 1]

inp = int(input("Enter the iteration till you wanna print a fibonacci sequence: "))
i = 2
def func(inp, i):
    flist.append(flist[-1] + flist[-2])
    i += 1
    print(i)
    if inp >= i:
        func(inp, i)
    else:
        print(flist)

func(inp, i)
