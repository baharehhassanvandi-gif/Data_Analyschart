
import matplotlib.pyplot as plt

class Basechart:
    def show(self):
        plt.show()

class Barchart(Basechart):
    def __init__(self,models,accuracy):
        self.models = models
        self.accuracy = accuracy
    def plot(self):
        plt.bar(self.models,self.accuracy)


models =['svm','KNN','RF','LR']
accuracy =[0.98,0.88,0.86,0.96] 
chart=Barchart(models,accuracy)  
chart.plot()
chart.show()


