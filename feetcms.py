def main ():
    print ("1. change feet to cms")
    print ("2. change cms to feet")
    print (" select either 1 or 2 ")

    selection = input("type which optoion you want mention the no :")

    if selection == "1":
       feet = float(input("write your Feet value here : "))
       cms  = 30.48*feet
       print ("Feet in Cms is ",cms)
       
    elif selection == "2":
        cms = float(input("write your Cms value here : "))
        feet = cms/30.48
        print ("Cms in feet is ",feet)
    else:
        print (" bitch ")
main()    
