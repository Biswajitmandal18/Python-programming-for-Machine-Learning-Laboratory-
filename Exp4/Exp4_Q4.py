n=int(input("Enter a positive number:")) 

sum=0
while(n!=0):
    r=n%10
    sum+=r
    n//=10
print(sum)