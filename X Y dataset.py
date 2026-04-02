import matplotlib.pyplot as plt
import numpy as np
import pandas as pd 

df = pd.read_csv("C:\\Users\\Isfahan\\Downloads\\x y dataset.csv")

x = df['x'].values
y = df['y'].values

coefficients = np.polyfit(x, y, 1)
polynomial = np.poly1d(coefficients)

y_fit = polynomial(x)

plt.scatter(x, y, label='Data points')
plt.plot(x, y_fit, color='red', label='Regression line')
plt.xlabel('X')
plt.ylabel('Y')
plt.title('Linear Regression')
plt.legend()
plt.show()