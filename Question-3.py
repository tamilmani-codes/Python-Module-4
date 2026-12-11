l = [24, 14, 3, 36, 41, 22, 15]
d = {}

for i in l:
    if i % 2 == 0:
        d[i] = 'Pair'
        
    else:
        d[i] = 'Impair'
        
print(d)