def count_vowels(str): 
    vowles="aeiouAEIOU"
    count=0
    for c in str:
        if c in vowles:
            count+=1
    return count
s=input("Enter a string: ")
count_vowels(s)