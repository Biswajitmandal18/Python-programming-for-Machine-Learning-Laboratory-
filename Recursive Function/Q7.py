def palindrom(s):
    if len(s)<=1:
        return True
    if s[0]!=s[-1]:
     return False 
    return palindrom(s[1:-1]) 
word=input("Enter word: ")
if palindrom(word):
   print("Palindrom") 
else:
   print("Not Palindrom")  