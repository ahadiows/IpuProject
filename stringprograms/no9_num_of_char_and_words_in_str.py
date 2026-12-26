givenstring = "Hello, World! abc abc bca dbca"

words = givenstring.split()
letters = list(givenstring)

for i in letters:
    if i == " ":
        letters.remove(" ")

print(givenstring)
print(f"There are {len(words)} words, in given sentence.")
print(f" There are {len(letters)} letters, in given sentence")
