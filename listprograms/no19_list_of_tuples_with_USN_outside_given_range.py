students = [
    ("Ali", "1CR24CS001"),
    ("Sara", "1CR24CS004"),
    ("Zain", "1CR24CS007"),
    ("Ayesha", "1CR24CS010"),
    ("Bilal", "1CR24CS012"),
    ("Hira", "1CR24CS015"),
    ("Omar", "1CR24CS018"),
    ("Noor", "1CR24CS021"),
    ("Saad", "1CR24CS025"),
    ("Maha", "1CR24CS029"),
    ("Tariq", "1CR24CS033"),
    ("Fatima", "1CR24CS038"),
    ("Hamza", "1CR24CS042"),
    ("Zoya", "1CR24CS047"),
    ("Usman", "1CR24CS050"),
]
studentsfinal = []
ul = 35
ll = 15

def foo(index, item):
    item = list(item[1])
    x = []
    x.append(item[-3])
    x.append(item[-2])
    x.append(item[-1])
    y = "".join(x)
    return int(y)


for index, item in enumerate(students):
	#print(foo(index, item))
    if foo(index, item) < ul and foo(index, item) > ll:
        studentsfinal.append(students[index])
else:
    print(studentsfinal)

