import matplotlib.pyplot as plt

def draw_boxplot(data):
   
    
    # ایجاد شکل و محور
    fig, ax = plt.subplots(figsize=(8, 5))

    # رسم نمودار جعبه‌ای
    ax.boxplot(
        data,
        patch_artist=True,
        
    )
    ax.set_title("Box Plot")
    plt.show()
    return fig, ax
    
group1 = [12, 15, 14, 18, 20, 22, 25, 30]
group2 = [10, 12, 15, 16, 18, 20, 22, 24]
group3 = [14, 16, 18, 20, 22, 24, 26, 50]

data = [group1, group2, group3]
draw_boxplot(data)

