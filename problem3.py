from sympy import isprime
numerosingo=600851475143
liste=set()

for a in range(1,int(numerosingo**0.5)+1):
    if numerosingo%a==0:
        if isprime(a):
            liste.add(a)
        if isprime(numerosingo//a):
            liste.add(numerosingo//a)
print(max(liste))
