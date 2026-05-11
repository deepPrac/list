# ==========================================
# PRACTICAL 2 : BACK PROPAGATION NETWORK
# ==========================================

import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

# Input Dataset (XOR Problem)
X = np.array([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
])

# Output Dataset
Y = np.array([
    [0],
    [1],
    [1],
    [0]
])

# Create Neural Network Model
model = Sequential()

# Hidden Layer
# Dense = Fully Connected Layer
# 4 neurons with ReLU activation
model.add(Dense(4, input_dim=2, activation='relu'))

# Output Layer
# 1 neuron with sigmoid activation
model.add(Dense(1, activation='sigmoid'))

# Compile Model
model.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

# Train Model
model.fit(X, Y, epochs=500, verbose=1)

# Predict Results
predictions = model.predict(X)

print("\nPredictions:")
for i in range(len(X)):
    print(X[i], "=>", predictions[i])