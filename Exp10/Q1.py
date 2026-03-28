class Employee:
    def __init__(self,empid,name,basic_pay):
        self.empid=empid
        self.name=name
        self.basic_pay=basic_pay
        self.ta=0
        self.da=0
        self.gross_pay=0
    def calc(self):
        self.ta=0.1*self.basic_pay
        self.da=0.4*self.basic_pay
        self.gross_pay=self.ta+self.da+self.basic_pay
    def disp(self):
        print("Name:",self.name)
        print("Empid:",self.empid)
        print("Basic_Pay:",self.basic_pay)
        print("TA:",self.ta)
        print("DA:",self.da) 
        print("Gross_pay:",self.gross_pay)
name=input("Enter Your name:")
empid=int(input("Enter your Empid:"))
basic_pay=float(input("Enter your basic pay:"))

emp=Employee(empid,name,basic_pay)
emp.calc()
emp.disp()
        
    