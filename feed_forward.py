# ==========================================
# PRACTICAL 3 : IRIS CLASSIFICATION USING FFNN
# ==========================================

import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.utils import to_categorical

# Load Iris Dataset
iris = load_iris()
X = iris.data
Y = iris.target

# Convert output into categorical values
Y = to_categorical(Y)

# Split dataset
X_train, X_test, Y_train, Y_test = train_test_split(
    X, Y, test_size=0.2, random_state=42
)

# Feature Scaling
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Function to create model

def create_model(optimizer_name):
    model = Sequential()

    # Hidden Layer 1
    model.add(Dense(16, activation='relu', input_shape=(4,)))

    # Hidden Layer 2
    model.add(Dense(8, activation='relu'))

    # Output Layer
    model.add(Dense(3, activation='softmax'))

    # Compile Model
    model.compile(
        optimizer=optimizer_name,
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )

    return model

# Different Optimizers
optimizers = ['adam', 'sgd', 'rmsprop']

for opt in optimizers:
    print(f"\nTraining using optimizer: {opt}")

    model = create_model(opt)

    model.fit(X_train, Y_train, epochs=50, batch_size=8, verbose=0)

    loss, accuracy = model.evaluate(X_test, Y_test, verbose=0)

    print(f"Accuracy using {opt}: {accuracy*100:.2f}%")