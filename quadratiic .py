print('ax^2 + bx + c = 0 ')
a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))
d = b**2 - 4*a*c  
if a == 0:
    print('u have no quadratic')
else:
    if d > 0:
        root1 = (-b + d**0.5) / (2 * a)
        root2 = (-b - d**0.5) / (2 * a)
        print(f"Unequal real roots: {root1} and {root2}")
    elif d == 0:
        root = -b / (2 * a)
        print(f"Equal real roots: {root}")
    else:
        print("No real roots")
