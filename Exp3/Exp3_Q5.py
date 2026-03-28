sub1=int(input("Enter the 1st subject mark:"))
sub2=int(input("Enter the 2nd subject mark:"))
sub3=int(input("Enter the 3rd subject mark:"))
sub4=int(input("Enter the 4th subject mark:"))
sub5=int(input("Enter the 5th subject mark:")) 

total=sub1+sub2+sub3+sub4+sub5 
percentage=(total/250)*100

if(percentage>=90 and percentage<=100):
    print("grade is O")
elif(percentage>=80 and percentage<90):
    print('grade is E')
elif(percentage>=70 and percentage<80):
    print('grade is A')
elif(percentage>=60 and percentage<70):
    print('grade is B')
elif(percentage>=50 and percentage<60):
    print('grade is C')
elif(percentage>=0 and percentage<50):
    print('grade is F')   