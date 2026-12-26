import random

givenlist = []

while True:
    yn = input("Press any button to continue, else enter q to exit. ")

    if yn != "q":
        givenlist.append(random.randint(1, 20))
        print(givenlist)
    else:
        print(givenlist)
        break
