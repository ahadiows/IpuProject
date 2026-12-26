num = 12312712837918273981729837129387128931
num = str(num)

l = list(num)

ln = len(l)
i = 0
summ = 0
print(i)
def sumoflist(l, i, summ):
    summ += int(l[i])
    i += 1
    if i == ln:
        print(summ)
    else:
        sumoflist(l, i, summ)
sumoflist(l, i, summ)


