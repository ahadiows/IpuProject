var = open("file_to_open.txt", "r")
txt = var.read()

count = 0

for i in txt:
	if i == "\n":
		count += 1
print(count)
