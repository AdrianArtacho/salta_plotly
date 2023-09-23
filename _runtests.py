import _plotCSV
import pandas as pd
import matplotlib.pyplot as plt

#-------------------
filepath = 'OUTPUT/test-14f.csv'
#-------------------

# if it is in a nested folder 'gui_abstractions/'
import gui_abstractions.gui_choosefile as gui_choosefile
filepath = gui_choosefile.main(["The title of the GUI dialog window", 'OUTPUT/', '.csv'])
print(filepath)

name_only = filepath.split('.')[0]

df = _plotCSV.main(filepath, True, True)
print(df.head())


option_kmeans = True
if option_kmeans:
    # Call the function to optimize K-Means clustering
    max_clusters = 10
    from _optimize_k import optimize_k_means
    optimal_k, cluster_centers_df = optimize_k_means(df, max_clusters)

    print("Optimal Number of Clusters:", optimal_k)

    cluster_centers_df.to_csv(name_only + '_clusters' + '.csv')
    print("Cluster Centers:")
    print(cluster_centers_df)

    # exit()

    # Display Histogram
    savepath = name_only + '_hist' + '.png'
    plt.hist(cluster_centers_df, bins=800)
    plt.savefig(savepath)
    plt.show()

option_convolution = True
if option_convolution:
    from _blur4 import gaussian_convolution
    smoothed_data = gaussian_convolution(df, kernel_width=1.2)  # kernel_width=0.5
    print(smoothed_data)

    smoothed_data.plot(x='x', y='y')

    savepath = name_only + '_convol' + '.png'
    plt.savefig(savepath)
    plt.show()