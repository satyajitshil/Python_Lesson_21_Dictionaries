x = {'Codingal' : 2, 'is' : 2, 'the' : 2, 'best' : 2, 'at coding' : 1}

print("The original dictionary is", str(x))

K = 2
res = 0

for key in x:
    if x[key] == K:
        res += 1

print("There is K in", x, res, " times.")