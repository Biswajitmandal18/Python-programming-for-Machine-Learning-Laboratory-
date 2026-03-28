
class Addition:
    def add(self,a,b):
        print("Addition:",a+b)
class Substraction:
    def sub(self,a,b):
        print("substraction:",a-b)
class Multiplication:
    def mul(self,a,b):
        print("Multiplication:",a*b) 
class Division:
    def div(self,a,b):
        if b==0:
            print("Division not performed.....!")
        else:
            print("Division:",a/b) 
class calculator(Addition,Substraction,Multiplication,Division):
    def res(self,data1,data2):
        self.data1=data1
        self.data2=data2 
a=float(input("Enter data1:"))
b=float(input("Enter Data2:")) 
obj=calculator()

obj.add(a,b)
obj.sub(a,b)
obj.mul(a,b)
obj.div(a,b)   



