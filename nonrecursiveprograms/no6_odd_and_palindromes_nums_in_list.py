inp = int(input("Enter the range till you want to check for potential palendromes: "))
endlist = []

for n in range(10, inp+1):
    first_list = []
    
    for i in str(n):
        first_list.append(i)

    second_list = first_list.copy()
    second_list.reverse()
    
    # print(first_list)
    # print(second_list)
    #print(n, first_list==second_list)
    if first_list==second_list and int(first_list[-1]) in [1,3,5,7,9]:
         #print(first_list[-1])
         x = ""
         x = "".join(first_list)
         endlist.append(x)
print(endlist)
