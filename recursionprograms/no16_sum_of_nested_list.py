glist = [[0],1,2,[3,4,[5,6,[7,8]]]]
g2list = list()
elist = list()

def feu(list1, list2, list3):
	if list1[0] == []:
		list1.pop(0)
	elif type(list1[0]) != list:
		list3.append(list1[0])
		list1.pop(0)
	else:
		#if type(list1[0]) == list:
		list2.append(list1[0][0])
		list1[0].pop(0)
	if len(list1) == 0 and len(list2) == 0:
		#print(elist, glist, g2list)
		#exit()
		pass
	elif len(g2list) == 0:
		feu(glist, g2list, elist)
	elif len(glist) == 0:
		feu(g2list, glist, elist)
	else:
		feu(list1, list2, list3)
		
feu(glist, g2list, elist)

print(elist, glist, g2list)
x = 0

for i in elist:
	x += i

print(x, "is the sum of the nested list")
