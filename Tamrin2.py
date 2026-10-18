import matplotlib.pyplot as plt
class ScatterPlotter:
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def plot(self, color='blue', size=30):
        plt.scatter(self.x ,self.y ,color= color) 
        
    def add_labels(self, xlabel, ylabel, title):
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.title('scatter')

x=[15,26,12,24,36,48,64]
y=[10,20,60,40,70,50,80]
chart = ScatterPlotter(x,y)
chart.plot(color='red',size=50)
chart.add_labels('X_value','Y_value','ScatterPlot')
plt.show()