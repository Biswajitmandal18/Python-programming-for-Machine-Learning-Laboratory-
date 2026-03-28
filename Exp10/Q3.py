class Product:
    def __init__(self,prod_id,prod_name):
        self.prod_id=prod_id
        self.prod_name=prod_name
        self.total_amount=0
    def calc(self):
        self.price=price 
        self.quantity=quantity
        self.total_amount=self.price*self.quantity 
    def disp(self):
        print("Product Name:",self.prod_name)
        print("Product id:",self.prod_id) 
        print("'Product price:",self.price) 
        print("Product Quantity:",self.quantity) 
        print("Total Amount:",self.total_amount) 
prod_id=int(input("Enter the product id:"))
prod_name=input("Enter the product Name:")
price=float(input("Enter the price:"))
quantity=float(input("Enter the Quantity:"))

obj=Product(prod_id,prod_name) 

obj.calc()
obj.disp() 