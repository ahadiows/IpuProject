n = input("Enter a String: ")
n = list(n)
first_list = []

#for i in n:
#    first_list.append(i)

def fu():
	if len(n) != len(first_list):
		first_list.append(n[len(first_list)])
		fu()
fu()

second_list = first_list.copy()
second_list.reverse()

print(first_list)
print(second_list)
print(first_list==second_list)
