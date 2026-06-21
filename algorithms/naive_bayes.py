import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.naive_bayes import GaussianNB

def run():
    data = pd.read_csv(
        "datasets/naive_bayes.csv"
    )

    le = LabelEncoder()
    encoded = data.copy()

    for col in encoded.columns:
        encoded[col] = le.fit_transform(
            encoded[col]
        )

    X = encoded.iloc[:, :-1]
    y = encoded.iloc[:, -1]

    model = GaussianNB()
    model.fit(X, y)

    # FIX: Wrap the input sample in a DataFrame with matching column names
    sample_df = pd.DataFrame([[0, 1, 1, 0]], columns=X.columns)
    prediction = model.predict(sample_df)

    return f"Prediction: {prediction[0]}"