inp = "the chicken caesar but does the chicken understand her does the chicken tender"

linp = inp.split(" ")
print(linp)
dic = {}

for i in linp:
    if i not in dic:
        dic[i] = 1
    else:
        dic[i] += 1

print(dic)
