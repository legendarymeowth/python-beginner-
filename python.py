#7 power 
"""
a = 3
b = 10
x = 1
for i in range(b):
    x = x*a
print(x)"""
#8 fraction sum
"""
a = 2
x = 0
for i in range(2,a+1,2):
    x = x + (1/i)
print(x)"""

#9 150 sum
"""
for i in range (1,151):
    print(i if i%5 == 0 else'not divisible')
    if i == 150:
           break"""
#10 cube
#n = 10
#x = 1
#for i in range (1,n):
#    x = i**3
#    print(x)
#12 non negative no 
"""
x = int(input('value of no :'))
maX = 0
if x > maX:
    maX = x
    while x > 0:
        x = int(input('the value enter :' ))
        if x > maX:
            maX = x
        else:
            pass
    print(maX)"""
#13 bmi
#w = float(input(' enter your weight here, enter in kg :'))
#h = float(input(' enter your height here, enter in cm :'))
#H = h/100
#bmi = w/(H)**2
#print('underweight' if bmi <= 18.5 else 'normal' if 18.5< bmi <=24.9 else 'overweight' if 24.9 < bmi <= 29.9 else 'obese' if bmi > 29.9 else '')
#14 quardinates
"""
n = int(input('enter your n value here :'))
q1 = []
q2 = []
q3 = []
q4 = []

for i in range (0,n):
    x,y = map(float,input(f'{i+1}: enter value here :').split())
    if x > 0 and y >0 :
        q1.append((x,y))
    if x <0 and y>0:
        q2.append((x,y))
    if x<0 and y<0:
        q3.append((x,y))
    if x>0 and y<0:
        q4.append((x,y))
print('quadrant one')
for x,y in q1:
    print(x,',',y)
print('quadrant two')
for x,y in q2:
    print(x,',',y)
print('quadrant three')
for x,y in q3:
    print(x,',',y)
print('quadrant four')
for x,y in q4 :
    print(x,',',y)
print"""
 




#17 cm and feet
"""
cmmin= int(input('enter value of MIN CM here :'))
cmmax= int(input('enter value of MAX CM here :'))
for i in range (cmmin, cmmax,10):
     print(i, '=',.3937*i,'inch')"""


#18 temp
"""
n = int(input('enter the no of days :'))
avg = input('type average if you want the average temp over the no of days :')
Htemp = []
Ptemp = []
Ctemp = []
heat = 0
c=0
try:
    for i in range (1,n+1):
        temp = float(input(f'day {i} temp :'))
        heat += temp
        if temp >= 85:
            Htemp.append(temp)
        if 60<= temp <= 84:
            Ptemp.append(temp)
        if temp < 60:
            Ctemp.append(temp)
except ValueError:
    print('type slowly and properly')
    c=1
if c==0:   
    print('high temp',Htemp)
    print('pleasent temp',Ptemp)
    print('cold temp',Ctemp)
    count = 0
    for i in Htemp:
       count += 1
    print('no of hot days ',count)
    count1 = 0
    for i in Ptemp:
       count1 += 1
    print('no of pleasent days ',count1)
    count2 = 0
    for i in Ctemp:
       count2 += 1
    print('no of cold days ',count2)

    if avg == 'average':
        print('average is ', heat/n)
    else:
        print('average was not asked by you')"""

#19 wind
"""

n = int(input("Enter the number of cities (n): "))


for i in range(1, n + 1):
    print(--- City {i} ---")
    speed = float(input("Enter wind speed (in knots): "))
    
    if speed < 1:
        description = "Calm"
    elif 1 <= speed <= 3:
        description = "Light air"
    elif 4 <= speed <= 27:
        description = "Breeze"
    elif 28 <= speed <= 47:
        description = "Gale"
    elif 48 <= speed <= 63:
        description = "Storm"
    else:
        description = "Hurricane"
        
    print(f"Wind Description: {description}")"""
#6 table
"""
# Ask user for a number
num = int(input("Enter a number to print its multiplication table: "))

# Print multiplication table up to 10
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")"""
#11 student marks
"""
n = int(input("Enter the number of students: "))

for i in range(n):
    print(f"--- Student {i+1} ---")
    roll_no = input("Enter Roll Number: ")
    m1 = float(input("Enter Mark 1: "))
    m2 = float(input("Enter Mark 2: "))
    m3 = float(input("Enter Mark 3: "))
    
    avg = (m1 + m2 + m3) / 3.0
    if avg >= 80:
        grade = 'A'
    elif avg >= 70:
        grade = 'B'
    elif avg >= 60:
        grade = 'C'
    elif avg >= 50:
        grade = 'D'
    else:
        grade = 'F'
        
    print(f"Roll No: {roll_no} | Average: {avg:.2f} | Grade: {grade}")"""
#20 retail
"""
total_sales = 0.0

print("Enter sales transactions (Enter 0 for product number to finish):")
while True:
    product_no = int(input("\nEnter product number (1-5, or 0 to stop): "))
    if product_no == 0:
        break
        
    quantity = int(input("Enter quantity sold: "))
    
    # Determine retail price based on product number
    if product_no == 1:
        price = 2.98
    elif product_no == 2:
        price = 4.50
    elif product_no == 3:
        price = 9.98
    elif product_no == 4:
        price = 4.49
    elif product_no == 5:
        price = 6.87
    else:
        print("Invalid product number! Please try again.")
        continue
        
    total_sales += price * quantity

print(f"\nTotal retail value of all products sold: ${total_sales:.2f}")"""
#21 fight departure
"""
time_str = input("Enter a 24-hour time (HH:MM): ")
hours, minutes = time_str.split(":")
user_time = int(hours) * 60 + int(minutes)


d1 = 8 * 60 + 0      
d2 = 9 * 60 + 43   
d3 = 11 * 60 + 19   
d4 = 12 * 60 + 47   
d5 = 14 * 60 + 0    
d6 = 15 * 60 + 45   
d7 = 19 * 60 + 0    
d8 = 21 * 60 + 45   


if user_time <= d1 + (d2 - d1) / 2:
    print("Closest departure time is 8:00 a.m., arriving at 10:16 a.m.")
elif user_time <= d2 + (d3 - d2) / 2:
    print("Closest departure time is 9:43 a.m., arriving at 11:52 a.m.")
elif user_time <= d3 + (d4 - d3) / 2:
    print("Closest departure time is 11:19 a.m., arriving at 1:31 p.m.")
elif user_time <= d4 + (d5 - d4) / 2:
    print("Closest departure time is 12:47 p.m., arriving at 3:00 p.m.")
elif user_time <= d5 + (d6 - d5) / 2:
    print("Closest departure time is 2:00 p.m., arriving at 4:08 p.m.")
elif user_time <= d6 + (d7 - d6) / 2:
    print("Closest departure time is 3:45 p.m., arriving at 5:55 p.m.")
elif user_time <= d7 + (d8 - d7) / 2:
    print("Closest departure time is 7:00 p.m., arriving at 9:20 p.m.")
else:
    print("Closest departure time is 9:45 p.m., arriving at 11:58 p.m.")"""


     
    














