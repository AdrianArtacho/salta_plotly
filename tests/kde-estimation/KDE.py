# R-Code from here:
# https://medium.com/analytics-vidhya/kernel-density-estimation-kernel-construction-and-bandwidth-optimization-using-maximum-b1dfce127073
# Converted here:
# https://www.codeconvert.ai/r-to-python-converter

import numpy as np
import matplotlib.pyplot as plt

data = np.array([65, 75, 67, 79, 81, 91])

plt.plot([], [], xlim=(50, 120), ylim=(0, 0.04), xlab='X', ylab='K (= density)')
exit()
h = 5.5
kernelpoints = np.arange(50, 151, 1)
kde = np.empty((len(kernelpoints), 0))
for i in range(len(data)):
    z = (kernelpoints - data[i]) / h
    multi = 1 / (np.sqrt(2 * np.pi))
    kerneld = (multi * np.exp(-0.5 * z**2)) / (len(data) * h)
    plt.plot(kernelpoints, kerneld, lwd=3)
    kde = np.column_stack((kde, kerneld))
kde_sum = np.sum(kde, axis=1)
plt.plot(kernelpoints, kde_sum, lwd=3, color='red')
plt.grid(True)
plt.show()
