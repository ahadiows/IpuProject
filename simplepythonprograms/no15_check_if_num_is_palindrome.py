n = input("Enter a number: ")

first_list = []

for i in n:
    first_list.append(i)

second_list = first_list.copy()
second_list.reverse()

print(first_list)
print(second_list)
print(first_list==second_list)
