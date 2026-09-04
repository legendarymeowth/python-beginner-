def main ():
    p = int(input("amount"))
    n = int(input("no of times"))
    r = float(input("rate"))
    t = int(input("no of years"))
    R = r/100
    gig = ( 1 + R/n)**(n*t)
    CA = p*gig
    print(CA)
main()

