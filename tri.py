side_1 = float(input('value of side A : '))
side_2 = float(input('value of side B : '))
side_3 = float(input('value of side C : '))
print('equilateral' if side_1 == side_2 and side_2 == side_3 else'') 
print('scalene' if (side_1 != side_2) and side_1 != side_3 and (side_2 != side_3) else '')
print('isoceles' if (side_1 == side_2 and side_1 != side_2) or (side_2 == side_3 and side_1 != side_2) or (side_3 == side_1 and side_3 != side_1) else '') 



