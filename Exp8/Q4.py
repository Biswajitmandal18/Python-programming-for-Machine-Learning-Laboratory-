def fact(n):
    return 1 if n==1 else n*fact(n-1)

n=int(input("Enter a number to find: ")) 
print(fact(n)) 