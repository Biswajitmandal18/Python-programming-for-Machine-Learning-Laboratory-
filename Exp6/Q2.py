dict1={ }

n=int(input("Enter the number of element:"))

for i in range(n):
    key=input("Enter the key: ")
    value=input("Enter the value:") 
    dict1[key]=value

dict2={ }
for k,v in dict1.items():
    dict2[v]=k

print("Dict1: ",dict1)
print("Dict2: ",dict2) 