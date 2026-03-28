n=input("Enter a sentence:") 
list1=n.split() 
print("\n list1 elements with index") 
for index,word in enumerate(list1):
    print(index,word) 
list2=list(range(1,len(list1)+1))
list3=list(zip(list1,list2))
print(list3) 






