#import string
#U = list(string.ascii_lowercase)
U = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
inp = input("Enter the string you want to check")
print(U)
print(inp)
inp = inp.lower()
for letter in U:
    print(letter)
    if letter not in inp:
        print("String is not an pangram")
        break
else:
    print("String is a pangram")
