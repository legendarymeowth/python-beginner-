"""begin = int(input('enter the start value here :'))
end = int(input('enter the end value here :'))
string = input('write your string here :')
for i in range(begin-1 , end):
    print(string[i],end='')

    
string = input('enter your string :')
Q = input('enter the character :')
for i in range (len(string)):
    if Q == string[i]:
        print(i+1)
        break
S = input('enter string here :')
D = input('enter character :')
for i in range(len(S)):
    if D != S[i]:
         print(S[i],end='')
w = input('enter your name :')
for i in range(len(w)):
    print(ord(w[i]),'',end='')"""
S = input('enter the sentence :')
w = input('enter the word u eant to change :')
for i in range(len(S)):
    print(ord(S[i]),end = '')
    if ord(S) == ord(w):
        print(ord(i))
    


