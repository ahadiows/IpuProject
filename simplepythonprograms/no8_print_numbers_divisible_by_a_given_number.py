given_range = int(input("Enter the range"))
num = int(input("Enter the number"))

ans_list = []
for i in range(given_range+1):
    if i % num == 0:
        print(i)
        ans_list.append(i)
print(ans_list)

