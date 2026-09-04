def display():
   
    print("Choose which operation you want to do:")
    print("1.. Addition +")
    print("2.. Subtraction -")
    print("3.. Multiplication *")
    print("4.. Division /")
    ivl = int(input("Plz type your choice here: "))
    a = int(input("Enter the value: "))
    b = int(input("Enter the value: "))
    try:
        if ivl == 1:
            print("Sum of given two numbers:", a + b)

        elif ivl == 2:
            print("Dif of given two numbers:", a - b)

        elif ivl == 3:
            print("Mul of given two numbers:", a * b)

        elif ivl == 4:
            print("Div of given two numbers:", a / b)

        else:
            print("Wrong choice")

    except ZeroDivisionError:
        print("Infinity")
display()
