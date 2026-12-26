inp = "the chicken caesar but does the chicken understand her does the chicken tender"

str1 = input("Enter the string you would to compare: ")
set1 = set(inp)
set2 = set(str1)

inter = set1.union(set2)
print(inter)
