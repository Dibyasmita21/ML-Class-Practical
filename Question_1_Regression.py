import numpy as np
import matplotlib.pyplot as plt

years = np.array([1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957])
values = np.array([346, 411, 392, 512, 626, 640, 611, 796])

slope, intercept = np.polyfit(years, values, 1)
regression_values = slope * years + intercept

plt.figure(figsize=(9, 5))
plt.scatter(years, values, label='Actual data points')

plt.plot(years, regression_values, color='red',
         label='Regression line')

plt.title('Year vs Value with Regression Line')
plt.xlabel('Year')
plt.ylabel('Value')
plt.xticks(years, rotation=45)
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend()
plt.tight_layout()
plt.savefig("Question_1_Regression.png", dpi=300)
plt.show()