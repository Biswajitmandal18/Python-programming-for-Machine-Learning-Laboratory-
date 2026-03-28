lis=[]
n=int(input("Enter number of elements:")) 

for i in range(n):
    lis.append(int(input()))

lis=list(set(lis))  
lis.sort() 

print("Soted List:",lis)
