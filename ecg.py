# ==========================================
# PRACTICAL 5 : ECG SIGNAL CLASSIFICATION
# ==========================================

import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv1D, MaxPooling1D
from tensorflow.keras.layers import Flatten, Dense, Dropout
import numpy as np

# Generate Dummy ECG Data
# Replace with actual ECG dataset if available
X = np.random.rand(1000, 100, 1)
Y = np.random.randint(0, 2, 1000)

# Different Hyperparameters
filters_list = [32, 64]
learning_rates = [0.001, 0.0001]

for filters in filters_list:
    for lr in learning_rates:

        print(f"\nTraining with Filters={filters}, Learning Rate={lr}")

        # CNN Model
        model = Sequential()

        # 1D Convolution Layer
        model.add(Conv1D(filters=filters,
                         kernel_size=3,
                         activation='relu',
                         input_shape=(100,1)))

        # Pooling Layer
        model.add(MaxPooling1D(pool_size=2))

        # Flatten Layer
        model.add(Flatten())

        # Dense Layer
        model.add(Dense(64, activation='relu'))

        # Dropout Layer
        model.add(Dropout(0.5))

        # Output Layer
        model.add(Dense(1, activation='sigmoid'))

        # Compile Model
        optimizer = tf.keras.optimizers.Adam(learning_rate=lr)

        model.compile(
            optimizer=optimizer,
            loss='binary_crossentropy',
            metrics=['accuracy']
        )

        model.fit(X, Y, epochs=5, batch_size=32, verbose=1)