time = float(input(' type the no.of hours you worked : '))
pay = float(input(' the pay per hour at your store/company : '))
ot = time-40
fp = time*pay
op = ot*(1.5*pay)
if ot > 0:
    fpn = fp+op
    print(fpn)
elif ot <= 0:
    print(fp)
else:
    print('')
