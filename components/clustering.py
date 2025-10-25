import numpy as np
from sklearn.cluster import KMeans


def assign_clusters(vectors, n_clusters=3):
    if vectors.shape[0] < n_clusters:
        n_clusters = max(1, vectors.shape[0])
    kmeans = KMeans(n_clusters=n_clusters, n_init=10, random_state=42)
    return kmeans.fit_predict(vectors)
