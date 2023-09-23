import _plotCSV
import pandas as pd
import matplotlib.pyplot as plt

df = _plotCSV.main('OUTPUT/test-14f.csv', True, True)
print(df.head())


# # Call the function to optimize K-Means clustering
# max_clusters = 10
# from _optimize_k import optimize_k_means
# optimal_k, cluster_centers_df = optimize_k_means(df, max_clusters)

# print("Optimal Number of Clusters:", optimal_k)
# print("Cluster Centers:")
# print(cluster_centers_df)

# # Display Histogram
# plt.hist(cluster_centers_df, bins=400)
# plt.show()

# Gaussian blur
df_array = df.to_numpy()
print("converted to numpy!")
width = 1.0     # width of the Gaussian kernel
from _blur import gaussian_convolution
convolved_array = gaussian_convolution(df_array, width)
print("convolution done!")