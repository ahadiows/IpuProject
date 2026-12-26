"""
using sieve of eratosthenes
"""

n = int(input("Enter the range you want to check"))
multiples_list = list(range(2, n+1))
output_list = multiples_list.copy()
primelist = []
rootn = int()
#print(multiples_list)
#print(output_list)


for k in range(n):
    if k*k >= n:
       rootn = k
       break

#print(rootn)

#print(multiples_list)
for i in multiples_list:
    for j in range(i+1, multiples_list[-1]+1):
        #print(j)
        if j % i != 0:
            if j not in primelist:
                primelist.append(j)
                #print(i, j)
                #print(multiples_list, primelist)
        else:
            #print(i, j)
            if j in output_list:
                output_list.remove(j)
            #print(multiples_list, primelist)
#print(primelist)
print(output_list)
