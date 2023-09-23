import numpy as np
import matplotlib.pyplot as plt

def generate_distribution_from_tuples_list(list_of_tuples_lists, num_samples=1000):
    """
    Generate a distribution based on a list of lists of tuples and sample points from it.

    Parameters:
    - list_of_tuples_lists: List of lists of tuples, where each tuple represents the lower and upper limits of an interval.
    - num_samples: int, the number of points to sample.

    Returns:
    - samples: NumPy array containing the generated samples.
    """
    samples = []

    for tuples_list in list_of_tuples_lists:
        # distribution = np.zeros(num_samples)
        
        for lower, upper in tuples_list:
            mean = (upper + lower) / 2.0
            std_dev = abs(upper - lower) / 2.0
            gaussian_samples = np.random.normal(loc=mean, scale=std_dev, size=num_samples) ##
            samples.extend(gaussian_samples)

    return np.array(samples)


# import numpy as np

def generate_points_from_intervals(intervals, num_points=1000):
    """
    Generate points from a distribution defined by intervals.

    Parameters:
    - intervals: List of lists of tuples, where each tuple represents the lower and upper limits of an interval.
    - num_points: int, the number of points to generate.

    Returns:
    - points: NumPy array containing the generated points.
    """
    points = []
    for interval in intervals:
        for _ in range(num_points):
            lower, upper = interval
            value = np.random.uniform(lower, upper) # 
            points.append(value)
    return np.array(points)


from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

def optimize_k_means(points, max_clusters=10):
    """
    Optimize the number of clusters (K) using K-Means clustering and silhouette score.

    Parameters:
    - points: NumPy array containing the generated points.
    - max_clusters: int, the maximum number of clusters to consider.

    Returns:
    - best_k: The optimal number of clusters.
    - cluster_centers: NumPy array containing the cluster centers.
    """
    best_score = -1
    best_k = 1
    cluster_centers = None

    for k in range(1, max_clusters + 1):
        kmeans = KMeans(n_clusters=k, random_state=0).fit(points)
        labels = kmeans.labels_
        if len(set(labels)) < 2:
            continue  # Skip clusters with only one label
        score = silhouette_score(points, labels)
        if score > best_score:
            best_score = score
            best_k = k
            cluster_centers = kmeans.cluster_centers_

    return best_k, cluster_centers

list_of_tuples_lists=[[(40, 56), (90, 120), (200, 240)], 
                      [(30, 46), (70, 90), (100, 140)],
                      [(25, 50), (80, 96), (150, 210)]]

generated_points = generate_distribution_from_tuples_list(list_of_tuples_lists)
# print(generated_points)

# Reshape your data either using array.reshape(-1, 1) 
# if your data has a single feature or array.reshape(1, -1) 
# if it contains a single sample.
generated_points = generated_points.reshape(-1, 1)

optimized_k_means = optimize_k_means(generated_points, max_clusters=20)
print(optimized_k_means)
print("done!")
exit()

plt.hist(optimized_k_means, bins=400)

plt.show()