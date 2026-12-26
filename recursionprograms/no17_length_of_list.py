l = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 1, 438712, "adsa", True,  1238]
a = 0
i = 0
def func(lis, i):
    i += 1
    try: 
        a = lis[i]
        func(lis, i)
    except:
        print(f"The length of the list is{i}")
func(l, i)
