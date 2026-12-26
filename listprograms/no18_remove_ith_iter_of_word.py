l = ["a", "b", "a", "c", "a", "d", "a", "e"]
word = "a"
occur = 3
iteration = 0

for i in l:
    if i == word:
        iteration+=1
        if iteration == occur:
            l.remove(i)
