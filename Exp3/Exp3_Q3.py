a=float(input("Enter the 1st number:"))
b=float(input("Enter the 2nd number:"))
c=float(input("Enter the 3rd number:")) 

if((a>b)and(a>c)):
    print(f"Greatest number is:{a}")
elif((b>a)and(b>c)):
   print(f"Greatest number is:{b}")  
else:
    print(f"Greatest number is:{c}")  