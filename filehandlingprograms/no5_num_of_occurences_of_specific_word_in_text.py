var = open("file_to_open.txt", "r")
txt = var.read()
count = 0
words = txt.split()
print(txt)
for i in words:
	if i == "chicken":
		count += 1
print(count)
