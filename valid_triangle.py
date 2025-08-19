#input three sides
a = float(input("enter first side: "))
b = float(input("enter second side: "))
c = float(input("enter third side: "))

if(a+b>c) and (a+c>b) and (b+c>a):
    print("triangle is valid")
else:
    print("triangle is not valid")
