# R-Code from here:
# https://medium.com/analytics-vidhya/kernel-density-estimation-kernel-construction-and-bandwidth-optimization-using-maximum-b1dfce127073
# Converted here:
# https://www.codeconvert.ai/r-to-python-converter

import numpy as np
import matplotlib.pyplot as plt

x = np.array([65, 75, 67, 79, 75, 63, 71, 83, 91, 95])
y = np.arange(50, 101, 1)
x = np.sort(x)
n = len(x)
u = np.subtract.outer(y, x)
    # exit()

def fmlcv(h):
    D = (1 / np.sqrt(2 * np.pi)) * np.exp(-0.5 * (u / h) ** 2)
    D = np.where(np.equal.outer(y, x), 0, D)
    D1 = np.log(np.sum(D, axis=0))
    D2 = np.log((n - 1) * h)
    Fx = D1 - D2
    return np.mean(Fx)

lower = 1
upper = 10
tol = 0.01
    # exit()

from scipy.optimize import minimize_scalar
obj = minimize_scalar(fmlcv, bounds=(lower, upper), tol=tol, method='bounded')
print(obj)
    # exit()

density = np.histogram(x, density=True)
print(density)
    # exit()
print(len(density[1]))
print(type(density[1]))
print(len(density[0]))
density0 = np.append(density[0],0.0)
    # exit()
plt.plot(density[1], density0, linewidth=4, color='purple')
    # exit()
density_obj = np.histogram(x, density=True, bins=obj.x)
exit()
plt.plot(density_obj[1], density_obj[0], linewidth=2, color='red', linestyle='dashed')
plt.legend(["KDE from R", "KDE from MLCV"], loc="upper right")
plt.show()

print(obj.x)
