print('please choose your convertion')
try:
    slx = float(input('type 1 for changing fahrenheit to celcius and type 2 to change celcius to fahernheit :'))
    if slx == 1:
        a = float(input('enter your fahrenheit :'))
        c = (a - 32)*(5/9)
        print(f'i have converted F to degree celcius :{c}')
    elif slx == 2:
        b = float(input('enter your degree celcius :'))
        f = b*(5/9) + 32
        print(f'i have converted degree celcius to F :{f}')
    else :
        print('print wrong value,  please enter either 1 or 2 only and read properly.....')
except ValueError:
    print('seriously.......  read properply')
          
