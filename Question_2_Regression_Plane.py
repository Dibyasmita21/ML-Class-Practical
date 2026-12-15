
import numpy as np
import matplotlib.pyplot as plt

X = np.array([
    [1, 0, 0],
    [1, 1, 0],
    [1, 0, 1],
    [1, 1, 1]
])

Y = np.array([
    [1],
    [3],
    [8],
    [7]
])

W = np.linalg.inv(X.T @ X) @ X.T @ Y
print(W)

t = np.linspace(0, 1, 11)
a, b = np.meshgrid(t, t)

w0, w1, w2 = W.ravel()
z = w0 + w1*a + w2*b

fig = plt.figure(figsize=(7, 6))
ax = fig.add_subplot(projection='3d', computed_zorder=False)

ax.plot_surface(a, b, z, color='#439ee9',
                edgecolor='#2776bd',
                linewidth=0.6, alpha=0.35, shade=False)

ax.scatter(X[:,1], X[:,2], Y.ravel(),
           color='#d43e15', s=95,
           depthshade=False, zorder=4)

for (_, x1, x2), y in zip(X, Y.ravel()):
    ax.text(x1, x2, y+0.35, str(y),
            ha='center', weight='bold',
            color='#932d10', fontsize=13, zorder=5)

ax.set(xlabel='x₁', ylabel='x₂', zlabel='y',
       zlim=(0, 8), xticks=[0, 0.5, 1],
       yticks=[0, 0.5, 1])

ax.view_init(elev=19, azim=-63)

ax.set_title('Regression Plane: y = 1.75 + 0.5x₁ + 5.5x₂',
             fontsize=13)

plt.tight_layout()
plt.savefig("Question_2_Regression_Plane.png", dpi=300)
plt.show()
