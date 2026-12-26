l = [0,1,2745,513,1234,5123,6,7,8, 123123, 1239,10]
ln = len(l)
i = 0
summ = 0
print(i)
def sumoflist(l, i, summ):
    summ += l[i]
    i += 1
    if i == ln:
        print(summ)
    else:
        sumoflist(l, i, summ)
sumoflist(l, i, summ)


