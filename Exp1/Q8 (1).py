import math 

a=int(input("Enter a number:"))
b=int(input("Enter a number:")) 
c=int(input("Enter a number:")) 

p=a+b+c 
s=p/2

area=math.sqrt(s*(s-a)*(s-b)*(s-c))  

print(f"Area of triangle={area} & perimeter of triangle={p}") 