print('hello')
try:
    a = float(input('mark 1 :'))
    b = float(input('mark 2 :'))
    c = float(input('mark 3 :'))
    
    if a > 100 or b > 100 or c > 100 or a <= 0 or b <= 0 or c <=0:
        print('type the correct value')
    else:
        avg = (a + b+ c)/3
        print('Avg is :',avg)
        
    def F ():
        if avg <= 40 or a <= 40 or b <= 40  or c <= 40:
            print("a Failed " if a <= 40 else '')
            print("b Failed " if b <= 40 else '')
            print("c Failed " if c <= 40 else '')
        else:
            pass
    def E ():
        if 40 < avg <= 50 or 40 < a <= 50  or 40 < b <= 50  or 40 < c <= 50:
            print("a got E" if 40 < a <= 50 else '')
            print("b got E" if 40 < b <= 50 else '')
            print("c got E" if 40 < c <= 50 else '')
        else:
            pass
    def D ():
        if 50 < avg <= 60 or 50 < a <= 60  or 50 < b <= 60  or 50 < c <= 60:
            print("a got D" if 50 < a <= 60 else '')
            print("b got D" if 50 < b <= 60 else '')
            print("c got D" if 50 < c <= 60 else '')
        else:
            pass
    def C ():
        if 60 < avg <= 70 or 60 < a <= 70  or 60 < b <= 70  or 60 < c <= 70:
            print("a got C" if 60 < a <= 70 else '')
            print("b got C" if 60 < b <= 70 else '')
            print("c got C" if 60 < c <= 70 else '')
        else:
            pass
    def B ():
         if 70 < avg <= 80 or 70 < a <= 80  or 70 < b <= 80  or 70 < c <= 80:
            print("a got B" if 70 < a <= 80 else '')
            print("b got B" if 70 < b <= 80 else '')
            print("c got B" if 70 < c <= 80 else '')
         else:
            pass
    def A ():
        if 80 < avg <= 100 or 80 < a <= 100  or 80 < b <= 100  or 80 < c <= 100:
            print("a got A" if 80 < a <= 100 else '')
            print("b got A" if 80 < b <= 100 else '')
            print("c got A" if 80 < c <= 100 else '')
        else:
            pass    
    A ()
    B ()
    C ()
    D ()
    E ()
    F ()

except ValueError :
    print('type the correct value plz')







