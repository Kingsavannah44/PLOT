import matplotlib.pyplot as plt
import numpy as np


categories = ['A', 'B', 'C', 'D', 'E'] 
values = [23, 45, 56, 78, 90] 
time_series = [1, 2, 3, 4, 5, 6] 
trend_data = [10, 12, 18, 25, 22, 30] 
random_data = np.random.randn(100)
x_scatter = np.random.rand(50) * 10 
y_scatter = 2 * x_scatter + np.random.randn(50) * 2



plt.figure(figsize=(7, 4)) 
plt.hist(trend_data, bins=5, color='b', alpha=0.7) 
plt.title('Histogram: Distribution of Trend Data') 
plt.xlabel('Value') 
plt.ylabel('Frequency') 
plt.grid(True) 
plt.show()