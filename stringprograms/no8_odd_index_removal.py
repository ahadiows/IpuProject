gs = "Hello, World! abc abc bca dbca"
fl = []
i = 0

for l in gs:
    if i % 2 != 0:
        fl.append(l)
    i += 1

print(fl)

fs = "".join(fl)

print(fs)
