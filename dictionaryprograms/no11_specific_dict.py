inp = "the quick brown fox jumps over the lazy dog but the dog does not jump over the fox"

linp = inp.split(" ")
dic = {}

for i in linp:
    j = list(i)
    k = j[0]
    if k not in dic.keys():
        dic[k] = [i]
    else:
        dic[k].append(i)


print(dic)
