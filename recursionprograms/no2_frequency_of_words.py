inp = "the chicken caesar but does the chicken understand her does the chicken tender"
linp = list(inp)
print(linp)
dic = {}
glet = input("Enter the letter: ")

def check(n, i, glet):
    if n[i] == glet:
        print("yes")
        if glet in dic:
            dic[glet] += 1
        else:
            dic[glet] = 0
    if i < len(linp) - 1:
        i += 1
        check(linp, i, glet)
    else:
        print("Finished")
        print(dic)
    

check(linp, 0, glet)
