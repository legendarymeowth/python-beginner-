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
print('quadrant one' ,q1)
print('quadrant two' ,q2)
print('quadrant three' ,q3)
print('quadrant four' ,q4)


 
