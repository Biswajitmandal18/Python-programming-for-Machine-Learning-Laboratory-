import matplotlib.pyplot as plt 
sizes=[15,30,45,10]
labels=['A','B','C','D'] 
colors=['gold','green','red',' skyblue'] 
explode=(0,0.1,0,0) 
plt.pie(sizes,explode=explode,labels=labels,colors=colors,shadow=True) 
plt.title("pie chart") 
plt.axis("Equal")
plt.show() 

import numpy as np 
x=np.linspace(-5,5,50)
y=np.meshgrid(-5,5,50)
z=np.sin(np.sqrt(x**2+y**2))
plt.contour(x,y,z,levels=10,cmap='viridis') 
plt.title('CONTOUR PLOT') 
plt.colorbar() 
plt.show() 