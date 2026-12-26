dic = {}
n = int(input("Enter the range: "))
for i in range(1, n+1):
    dic.update({i: i*i})
print(dic)
