import pandas as pd

def run():
    data = pd.read_csv("datasets/training_data.csv")

    X = data.iloc[:, :-1]
    y = data.iloc[:, -1]

    hypothesis = None

    for i in range(len(y)):
        if str(y.iloc[i]).strip().lower() == "yes":
            if hypothesis is None:
                hypothesis = list(X.iloc[i])
            else:
                for j in range(len(hypothesis)):
                    if hypothesis[j] != X.iloc[i, j]:
                        hypothesis[j] = "?"

    return f"Final Hypothesis:\n{hypothesis}"