cm = float(input("Enter your height in centimeters: "))

iinches = cm/2.54
ffeet = iinches/12
feet = int(ffeet)
inches = (ffeet-feet)*12

print(f"Your height in feet and inches is {feet} feet, and {inches} inches.")
