p=float(input("Enter the price:"))
t=float(input("Enter the time:"))
r=float(input("Enter the rate:")) 

SI=(p*t*r)/100
print("Simple interest is",SI) 
CI=p*(1+r)**t
print("Compound interest is:",CI)
