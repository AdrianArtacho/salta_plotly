""" You can use the following Python script to optimize the number of clusters (K) 
    using K-Means clustering and the silhouette score. 
    This script takes a DataFrame with x and y values and an integer 
    specifying the maximum number of clusters to consider as input and returns 
    the optimal number of clusters and a DataFrame with the cluster centers:

"""

import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

def optimize_k_means(df, max_clusters):
    # Extract the x and y values from the DataFrame
    X = df.values

    # Initialize variables to store the best silhouette score and corresponding K
    best_score = -1
    best_k = 2  # Minimum number of clusters

    # Initialize an empty DataFrame to store cluster centers
    cluster_centers_df = pd.DataFrame(columns=['Cluster', 'Center_X', 'Center_Y'])

    # Loop through different values of K
    for k in range(2, max_clusters + 1):
        kmeans = KMeans(n_clusters=k, random_state=42)
        kmeans.fit(X)
        
        # Compute the silhouette score for this K
        silhouette_avg = silhouette_score(X, kmeans.labels_)
        
        # If the silhouette score is better than the previous best, update the best values
        if silhouette_avg > best_score:
            best_score = silhouette_avg
            best_k = k
            cluster_centers = kmeans.cluster_centers_
        
    # Create a DataFrame to store cluster centers
    for i, center in enumerate(cluster_centers):
        # cluster_centers_df = cluster_centers_df.append({'Cluster': i+1, 'Center_X': center[0], 'Center_Y': center[1]}, ignore_index=True)
        cluster_centers_df = pd.concat([cluster_centers_df, 
                                        pd.DataFrame([{'Cluster': i+1, 'Center_X': center[0], 'Center_Y': center[1]}])], 
                                        ignore_index=True)

    return best_k, cluster_centers_df

# Example usage:
if __name__ == "__main__":
    # Create a sample DataFrame with x and y values
    data = {'X': [1, 2, 3, 10, 11, 12, 20, 21, 22],
            'Y': [1, 2, 3, 10, 11, 12, 20, 21, 22]}
    df = pd.DataFrame(data)

    # Set the maximum number of clusters to consider
    max_clusters = 5

    # Call the function to optimize K-Means clustering
    optimal_k, cluster_centers_df = optimize_k_means(df, max_clusters)

    print("Optimal Number of Clusters:", optimal_k)
    print("Cluster Centers:")
    print(cluster_centers_df)
