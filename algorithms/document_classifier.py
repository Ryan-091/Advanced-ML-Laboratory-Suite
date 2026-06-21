from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

def run():

    docs = [
        "I love machine learning",
        "Artificial intelligence is amazing",
        "Football is a great sport",
        "Cricket is popular"
    ]

    labels = [
        "AI",
        "AI",
        "Sports",
        "Sports"
    ]

    vectorizer = CountVectorizer()

    X = vectorizer.fit_transform(docs)

    model = MultinomialNB()

    model.fit(X, labels)

    test = vectorizer.transform(
        ["machine learning techniques"]
    )

    prediction = model.predict(test)

    return (
        "Document Classification\n\n"
        f"Prediction: {prediction[0]}"
    )