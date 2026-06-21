import numpy as np

def run():

    X = np.array([
        [1],
        [2],
        [3],
        [4],
        [5]
    ])

    y = np.array([
        1.2,
        1.9,
        3.1,
        3.9,
        5.1
    ])

    x_query = 3.5

    prediction = np.interp(
        x_query,
        X.flatten(),
        y
    )

    return (
        "Locally Weighted Regression\n\n"
        f"Prediction at {x_query}: "
        f"{prediction:.3f}"
    )