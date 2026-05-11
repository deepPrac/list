# ==========================================
# PRACTICAL 8 : GAN FOR IMAGE GENERATION
# ==========================================

import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Reshape, Flatten
from tensorflow.keras.layers import Conv2D, Conv2DTranspose
from tensorflow.keras.layers import LeakyReLU, Dropout
import numpy as np

# Generator Model

def build_generator():
    model = Sequential()

    model.add(Dense(128 * 7 * 7, input_dim=100))
    model.add(LeakyReLU(alpha=0.2))

    model.add(Reshape((7, 7, 128)))

    model.add(Conv2DTranspose(128, (4,4), strides=(2,2), padding='same'))
    model.add(LeakyReLU(alpha=0.2))

    model.add(Conv2DTranspose(1, (4,4), strides=(2,2), padding='same', activation='sigmoid'))

    return model

# Discriminator Model

def build_discriminator():
    model = Sequential()

    model.add(Conv2D(64, (3,3), strides=(2,2), padding='same', input_shape=(28,28,1)))
    model.add(LeakyReLU(alpha=0.2))
    model.add(Dropout(0.4))

    model.add(Flatten())
    model.add(Dense(1, activation='sigmoid'))

    model.compile(
        optimizer='adam',
        loss='binary_crossentropy',
        metrics=['accuracy']
    )

    return model

# Create Models
generator = build_generator()
discriminator = build_discriminator()

print(generator.summary())
print(discriminator.summary())