x = [5,6,1,4,7,9]
max = None
for i in range(len(x)):
    if max is None or x[i] > max:
        max = x[i]
print(max)