import pandas as pd

def run():
    data = pd.read_csv("datasets/training_data.csv")

    X = data.iloc[:, :-1].values
    y = data.iloc[:, -1].values

    S = None

    for i, label in enumerate(y):
        if str(label).strip().lower() == "yes":
            S = list(X[i])
            break

    G = [["?" for _ in range(len(S))]]

    def consistent(hypothesis, example):
        return all(
            h == "?" or h == value
            for h, value in zip(hypothesis, example)
        )

    for i, example in enumerate(X):
        label = str(y[i]).strip().lower()

        if label == "yes":
            G = [g for g in G if consistent(g, example)]

            for j in range(len(S)):
                if S[j] != example[j]:
                    S[j] = "?"
        else:
            new_G = []

            for g in G:
                if consistent(g, example):
                    for j in range(len(g)):
                        if (
                            g[j] == "?"
                            and S[j] != "?"
                            and S[j] != example[j]
                        ):
                            new_hyp = g.copy()
                            new_hyp[j] = S[j]
                            new_G.append(new_hyp)
                else:
                    new_G.append(g)

            G = new_G

    result = "Specific Boundary S:\n"
    result += str(S)
    result += "\n\nGeneral Boundary G:\n"

    for g in G:
        result += str(g) + "\n"

    return result