d = {}

while True:
    key = input("Enter the key: (enter q to exit) ")
    if key == "q" or key == "Q":
        break
    val = input("Enter the value: ")

    d[key] = val
    
#d[56] = "ef"
print(d)
