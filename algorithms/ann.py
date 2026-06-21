import numpy as np

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def sigmoid_derivative(x):
    return x * (1 - x)

def run():

    X = np.array([
        [0,0],
        [0,1],
        [1,0],
        [1,1]
    ])

    y = np.array([
        [0],
        [1],
        [1],
        [0]
    ])

    np.random.seed(1)

    input_neurons = 2
    hidden_neurons = 4
    output_neurons = 1

    wh = np.random.uniform(
        size=(input_neurons, hidden_neurons)
    )

    bh = np.random.uniform(
        size=(1, hidden_neurons)
    )

    wo = np.random.uniform(
        size=(hidden_neurons, output_neurons)
    )

    bo = np.random.uniform(
        size=(1, output_neurons)
    )

    lr = 0.1

    for _ in range(1000):

        hidden_input = np.dot(X, wh) + bh
        hidden_output = sigmoid(hidden_input)

        output_input = np.dot(hidden_output, wo) + bo
        predicted = sigmoid(output_input)

        error = y - predicted

        d_predicted = error * sigmoid_derivative(predicted)

        error_hidden = d_predicted.dot(wo.T)

        d_hidden = error_hidden * sigmoid_derivative(hidden_output)

        wo += hidden_output.T.dot(d_predicted) * lr
        bo += np.sum(d_predicted, axis=0, keepdims=True) * lr

        wh += X.T.dot(d_hidden) * lr
        bh += np.sum(d_hidden, axis=0, keepdims=True) * lr

    return f"Predicted Output:\n{predicted}"