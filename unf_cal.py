print('type first which operator you want then type your first number and second number...... remember your order of number the operation will be done that way only')
Op = input(' assignment operator here :')
a = int(input('first numeber enter :'))
b = int(input('second number enter :'))
if Op =='+':
    print(f'{a + b}')
elif Op =='-':
    print(f'{a-b}')
elif Op =='*':
    print(f'{a*b}')
elif Op =='/':
    print(f'{a/b}')
elif Op =='**':
    print(f'{a**b}')
else:
    pass
