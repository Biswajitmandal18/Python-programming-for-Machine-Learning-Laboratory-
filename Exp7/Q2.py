m=int(input("Enter a number:"))
n=int(input("Enter a number:"))   

print("Prime numbers between m and n are: ") 

for i in range(m,n+1):
    if i>1:
        for j in range(2,i):
            if i%j==0:
             break
            else:
               print(i,end=" ")