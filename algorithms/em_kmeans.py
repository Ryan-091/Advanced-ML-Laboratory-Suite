from sklearn.cluster import KMeans
from sklearn.datasets import load_iris

def run():

    iris = load_iris()

    X = iris.data

    model = KMeans(
        n_clusters=3,
        random_state=42,
        n_init=10
    )

    model.fit(X)

    centers = model.cluster_centers_

    return (
        "K-Means Clustering\n\n"
        f"Centers:\n{centers}"
    )