import matplotlib.pyplot as plt 
x=[1,2,3,4,5]
y=[5,6,7,8,9] 
plt.scatter(x,y,color='b',label="scatter points") 
plt.title("Scatter plot")
plt.xlabel("x_axis") 
plt.legend()
plt.show() 


categories=['A','B','C','D','E']
values=[3,7,8,9] 
plt.bar(categories,values="g",label="Bar data")      
plt.title('Bar plot')
plt.ylabel('values') 
plt.legend()
plt.show() 