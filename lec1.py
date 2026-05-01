# /*foundataion in machine learning

import matplotlib.pyplot as plt
# x= [1,2,3,4]
# y1=[10,20,30,40]
# y2=[40,30,20,10]
# plt.subplot(1,2,1)
# plt.plot(x,y1)
# plt.title("Plot 1")
# plt.subplot(1,2,2)
# plt.plot(x,y2)
# plt.title("Plot 2")
# plt.show()

#customize the plot
x=[1,2,3,4,5]
y1=[10,20,25,30,40]
y2=[40,35,30,25,20]
#plotting first line
plt.plot(x,y1,
         linestyle='--', #dashed line

         marker='o', #circle marker
         linewidth=2,
         label='Sales 2024')
#plotting second line
plt.plot(x,y2,
         linestyle="_", #solitd line
         marker='s', #square marker
         linewidth=3,
         label='Sales 2025')
#cusgtomizing title and labels

plt.title("Comapny Sales Comparision", fontsize=14,color='dark')
plt.xlabel("Months",fontsize=12)
plt.ylabel("Sales(in thousands)",fontsize=12)
#Grid
plt.grid(True,linestyle='--',alpha=0.5)
#legend
plt.legend(loc='lower left')
#show plot
plt.show()