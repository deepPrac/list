# ==========================================
# PRACTICAL 1 : PERCEPTRON MODEL
# ==========================================

# Import required libraries
import numpy as np

# Input Dataset
# Logic AND Gate
X = np.array([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
])

# Expected Output
Y = np.array([0, 0, 0, 1])

# Initialize weights and bias
weights = np.zeros(X.shape[1])
bias = 0

# Learning rate controls weight updates
learning_rate = 0.1

# Number of iterations
epochs = 10

# Activation Function
# Returns 1 if value >= 0 else 0

def activation_function(x):
    return 1 if x >= 0 else 0

# Training the perceptron
for epoch in range(epochs):
    print(f"Epoch {epoch+1}")

    for i in range(len(X)):
        # Weighted sum
        linear_output = np.dot(X[i], weights) + bias

        # Predicted Output
        prediction = activation_function(linear_output)

        # Calculate Error
        error = Y[i] - prediction

        # Update weights and bias
        weights += learning_rate * error * X[i]
        bias += learning_rate * error

        print(f"Input: {X[i]}, Prediction: {prediction}, Error: {error}")

# Final Output
print("\nFinal Weights:", weights)
print("Final Bias:", bias)

# Testing
for i in range(len(X)):
    output = activation_function(np.dot(X[i], weights) + bias)
    print(f"Input: {X[i]} => Output: {output}")