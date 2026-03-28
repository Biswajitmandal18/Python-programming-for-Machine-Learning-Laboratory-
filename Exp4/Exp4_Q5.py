n=int(input("Enter a number:")) 

temp=n 
sum=0 
while(temp!=0):
    sum=(sum*10)+(temp%10) 
    temp//=10
if(n==sum):
   print("Palindrom")
else:
    print("Not a Palindrom")
