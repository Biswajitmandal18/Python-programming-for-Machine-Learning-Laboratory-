n=int(input("Enter a number:"))  
a,b=0,1
if(n<0):
    print("Enter a positive number.")
elif(n==1):
    print(a) 
else:
    print("Fibonacci series:")
    print(a,b,end=" ")
    i=3
    while(i<n):
        c=a+b
        print(c)
        a=b
        b=c
        i=i+1