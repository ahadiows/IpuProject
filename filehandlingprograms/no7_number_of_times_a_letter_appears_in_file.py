var = open("file_to_open.txt", "r")
txt = var.read()
count = 0
words = list(txt)
#print(txt)
for i in words:
	if i == "a":
		count += 1
print(count)
