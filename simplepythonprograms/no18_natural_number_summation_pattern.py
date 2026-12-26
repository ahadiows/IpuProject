n = int(input("Enter the number: "))

nstr = ""
endstr = "0"
givensum = 0
for i in range(1, n+1 ):
    #print(iteration)
    givensum += i
    nstr = ''.join(f" + {i}")
    endstr += nstr
    print(f"{endstr} = {givensum}")
    
