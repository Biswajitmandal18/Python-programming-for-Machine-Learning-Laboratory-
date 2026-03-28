# wap to create two lists containing 5 integrts and second list containing 5 strings.Print both lists one element from each list combined ata time. 

list1=[1,2,3,4,5]
list2=["A","B","C","D","E"] 
s=[] 
for i in range(len(list1)):
    s.append(str(list1[i])) 
    s.append(list2[i]) 
print(s) 