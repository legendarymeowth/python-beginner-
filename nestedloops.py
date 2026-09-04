n = int(input('enter the no of items :'))
v = int(input('enter the no of variety :'))
variety = []
items = []
for i in range (1,v+1):
    c = input('enter types of variety here ')
    variety.append(c)
for i in range (1,n+1):
    m = input('enter the object here ')
    items.append(m)
for j in variety:
    for i in items:
        print(f'{j} sized {i} ' )
    print()

    
