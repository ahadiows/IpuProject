glist = [[0],1,2,[3,4,[5,6,[7,8]]]]
elist = list()

#i = 0


while glist != []:

	if glist[0] == []:
		glist.pop(0)
	elif type(glist[0]) != list:
		elist.append(glist[0])
		glist.pop(0)
	else:
		glist.append(glist[0][0])
		#x = glist.index(i)
		glist[0].pop(0)
print(elist, glist)
