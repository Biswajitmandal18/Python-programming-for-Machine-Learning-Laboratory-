def count_digits(n):
    if n==0:
        return 0 
    else:
        return 1+count_digits(n//10) 
num=int(input("Enter a number: ")) 
print("Number of Digits: ",count_digits(num)) 
