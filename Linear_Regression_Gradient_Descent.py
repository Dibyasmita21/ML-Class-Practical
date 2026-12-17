import numpy as np
import matplotlib.pyplot as plt

x = np.array([1, 2, 3, 4])
y = np.array([3, 4, 6, 7])

w0 = 0
w1 = 0
alpha = 0.01
n = len(x)

plt.scatter(x, y, color='blue', label='Actual Data')

for i in range(3):
    y_pred = w0 + w1 * x

    dw0 = (-2/n) * np.sum(y - y_pred)
    dw1 = (-2/n) * np.sum(x * (y - y_pred))

    w0 = w0 - alpha * dw0
    w1 = w1 - alpha * dw1

    print(f"Iteration {i+1}: w0 = {w0:.7f}, w1 = {w1:.7f}")

    plt.plot(x, w0 + w1*x, label=f'Iteration {i+1}')

plt.xlabel('X')
plt.ylabel('Y')
plt.title('Linear Regression using Gradient Descent')
plt.legend()
plt.grid(True)
plt.savefig('Linear_Regression_Gradient_Descent.png')
plt.show()