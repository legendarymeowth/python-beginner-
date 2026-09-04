m,y = map(int,input('enter your month and year[leave space in btw plz] :' ).split())
if m in (1 , 3 , 5 , 7 , 8 , 10 , 12):
    print('your month has 31 days')
elif m in (4 , 6 , 9 , 11):
      print('your month has 30 ')
elif m == 2 and y%4 == 0:
    print('your month has 29 days')
else:
    print('your month has 28 days')
    
    

    

