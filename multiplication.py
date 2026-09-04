n = int(input('enter value here :'))
e=[]
o=[]
for i in range (1,11):
    if (i**n)%2 == 0:
        e.append(i**n)
    else:
        o.append(i**n)

print("Even Stuffs:")
for i in e:
    print(i)
print("Odd Stuffs :")
for i in o:
    print(i)
    
