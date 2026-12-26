givenstring = "abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz"
givenstring.lower()
vowels = ["a", "e", "i", "o", "u"]
counter = 0
for i in givenstring:
    if i in vowels:
        counter +=1

print(counter)
