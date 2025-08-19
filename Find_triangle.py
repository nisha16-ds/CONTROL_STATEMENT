# Input angles
a = float(input("Enter first angle: "))
b = float(input("Enter second angle: "))
c = float(input("Enter third angle: "))

# Check validity
if a + b + c == 180 and min(a, b, c) > 0:
    if 90 in (a, b, c):
        print("Right triangle")
    elif max(a, b, c) > 90:
        print("Obtuse triangle")
    else:
        print("Acute triangle")
else:
    print("Invalid triangle")


