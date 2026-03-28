import math
a=float(input("Enter for a:"))
b=float(input("Enter for b:"))
c=float(input("Enter for c:")) 

d=b**2-4*a*c

if(d>0):
    r1=(-b+math.sqrt(d)/(2*a))
    r2=(-b-math.sqrt(d)/(2*a))
    print("no real roots",r1,r2)
elif(d==0):
    root=-b/2*a
    print(root)    