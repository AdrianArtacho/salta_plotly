# https://medium.com/@tinonucera/kernel-density-estimation-from-scratch-in-python-f2b5ebca190c

# First of all, we generate a random sample of a gaussian mixture distribution.
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

plt.style.use("seaborn")
plt.rcParams["figure.dpi"] = 100    # 600

np.random.seed(1000)
# First, we generate a vector of random numbers. We will use a gaussian mixture in this case.
z = np.concatenate((np.random.randn(1000)*2-3,np.random.randn(1000)*1+1))

plt.hist(z, density=True, bins=np.arange(-10,5,0.5))
plt.xlabel("z")
# plt.show()


def kde(x, sampling=np.linspace(-10,10,100)):
    #get number of points
    n = x.shape[0]
    #determine bandwidth
    h = (4/3)**0.2 * np.std(x) * n**(-0.2)
    #generate the basis for the kde function
    bases = [ norm.pdf(sampling, loc = x_i, scale=h)[:,None] for x_i in x]
    #concatenate them in a large array
    bases = np.concatenate(bases,axis=1)
    #then sum horizontally
    bases_summed = np.sum(bases,axis=1)
    #final normalize by the number of points in x
    kde_line = bases_summed/n
    
    return (sampling,kde_line)

import seaborn as sns

kde_out = kde(z)
plt.plot(kde_out[0],kde_out[1], label="Our KDE Implementation")
sns.kdeplot(z, label="Seaborn KDE Implementation")
plt.legend(loc="upper left")
plt.xlabel("z")
plt.show()