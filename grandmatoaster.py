B = 50
A = 10
tempc = float(input(' plz enter you current temperature :   '))
if tempc >= A and tempc <= B :
    choice = input('should i increase temp or decrease temp? : ')
    if choice == 'yes':
       print('type ac to lower temp and to higher the temp type heat.')
       sub_choice = input("type ur choice here : ")       
       if sub_choice == 'ac':
           print('lowering room temp')
       elif sub_choice == 'heat':
           print('increasine room temp')
    elif choice == 'no':
        print("ok")
    else :
        print("type yes or no only plz")
   
elif tempc <= A :
    chtooc = input('should i on the heater : ')
    if chtooc == 'yes':
        print('onning ur heater')
    else :
        print ('ok')
elif tempc >= B:
    chtooh = input(' should i on the air conditioner ')
    if chtooh == 'yes':
        print('onning ur ac ')
    else :
        print ('ok')
