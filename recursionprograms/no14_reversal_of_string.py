st = "the chicken caesar but does the chicken hear her does the chicken understand her does the chicken tender"

l = list(st)
s = list()

def foo():
	s.append(l[-1])
	l.pop(-1)
	if l != []:
		foo()

foo()
#print(s)

endw = ""
endw = "".join(s)
print(endw)
