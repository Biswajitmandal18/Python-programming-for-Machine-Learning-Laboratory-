a=int(input("Enter 1st number:"))
b=int(input("Enter 2nd number:"))
c=int(input("Enter 3rd number:")) 

while(b!=0):
    if(b==0):
        break
    temp=a
    a=b
    b=temp%b 

while(c!=0):
    if(c==0):
        break
    temp=a
    a=c
    c=temp%c 
print(a)  