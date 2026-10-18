import matplotlib.pyplot as plt
def plot_line(x,y,title):
    fig,ax = plt.subplots(figsize=(8,6))
    ax.plot(x,y)
    ax.set_title("L")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid(linestyle="--")
    plt.show()


x=[3,6,12,24]
y=[10,20,60,40]
plot_line(x,y,"L")