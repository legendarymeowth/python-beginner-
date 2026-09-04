yr = int(input('enter your year :'))
if yr%4 != 0:
    print('not a leap year')
elif yr%100 == 0:
    print('leap year' if yr%400 == 0 else 'not leap year')
elif yr%4 == 0 and yr%100 != 0:
    print('leap year')
else:
    pass
    
    
