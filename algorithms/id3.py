import pandas as pd
import math
from collections import Counter

def entropy(labels):
    total = len(labels)
    counts = Counter(labels)

    value = 0

    for count in counts.values():
        p = count / total
        value -= p * math.log2(p)

    return value

def information_gain(data, attribute, target):
    total_entropy = entropy(data[target])

    weighted_entropy = 0

    for value in data[attribute].unique():
        subset = data[data[attribute] == value]

        weight = len(subset) / len(data)

        weighted_entropy += (
            weight * entropy(subset[target])
        )

    return total_entropy - weighted_entropy

def id3(data, attributes, target):

    labels = list(data[target])

    if len(set(labels)) == 1:
        return labels[0]

    if len(attributes) == 0:
        return Counter(labels).most_common(1)[0][0]

    gains = [
        information_gain(data, attr, target)
        for attr in attributes
    ]

    best_attribute = attributes[
        gains.index(max(gains))
    ]

    tree = {best_attribute: {}}

    remaining = [
        a for a in attributes
        if a != best_attribute
    ]

    for value in data[best_attribute].unique():

        subset = data[
            data[best_attribute] == value
        ]

        tree[best_attribute][value] = id3(
            subset,
            remaining,
            target
        )

    return tree

def classify(sample, tree):

    if not isinstance(tree, dict):
        return tree

    root = next(iter(tree))

    value = sample[root]

    if value in tree[root]:
        return classify(
            sample,
            tree[root][value]
        )

    return "Unknown"

def run():

    data = pd.read_csv(
        "datasets/play_tennis.csv"
    )

    attributes = list(data.columns[:-1])

    target = "PlayTennis"

    tree = id3(
        data,
        attributes,
        target
    )

    sample = {
        "Outlook": "Sunny",
        "Temperature": "Cool",
        "Humidity": "High",
        "Wind": "Strong"
    }

    prediction = classify(
        sample,
        tree
    )

    return (
        f"Decision Tree:\n{tree}\n\n"
        f"Prediction: {prediction}"
    )