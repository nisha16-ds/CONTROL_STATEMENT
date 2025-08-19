a = int(input("enter the first number:"))
b = int(input("enter the second number:"))
c = int(input("enter the third number:"))
if(a<b and  a<c):
    print("a is minimum")
elif(b<c and b<a):
    print("b is minimum")
else:
    print("c is minimum")
