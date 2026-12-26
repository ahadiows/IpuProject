gs = "The quick brown fox jumps over the lazy dog"
cl = 0
cu = 0

for i in gs:
    if i.islower():
        cl += 1
    elif i.isupper():
        cu += 1

print(f" The number of lowercase letters is {cl}, and the number of uppercase letters is {cu}")
