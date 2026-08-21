def checko(a):
    return str(a)==str(a)[::-1]
biggest=0
for a in range(100,1000):
    for b in range(100,1000):
        if checko(a*b) and a*b>biggest:
            biggest = a*b
print(biggest)