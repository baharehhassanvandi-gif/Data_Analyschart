import numpy as np
import matplotlib.pyplot as plt
#histogram
data = np.array([12,15,18,20,17,14,
16,19,15,13,18,22,16,17,14,20,19,15,18])
fig,ax = plt.subplots(figsize=(8,6))
ax.hist(data, bins = 10 ,color ='green')
mean = data.mean()
std = data.std()
ax.axvline(mean ,color='red',linestyle = '--')
ax.set_title("Histogram - std ="+str(round(std,2)))

ax.set_xlabel('value')
ax.set_ylabel('Frequency')         
plt.show()
