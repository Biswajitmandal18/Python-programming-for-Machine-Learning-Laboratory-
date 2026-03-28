str=input("Enter a string:")

words=str.split()
print("Words contains in str is",len(words)) 
palindrom_count=0
for word in words:
    if word.lower()==word[::-1].lower():
     palindrom_count+=1
print("No of palindrom it contains: ",palindrom_count) 
print("Print each word in reverse order: ") 
for word in words:
   print(word[::-1])