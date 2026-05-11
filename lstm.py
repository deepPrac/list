# ==========================================
# PRACTICAL 7 : LSTM SENTIMENT ANALYSIS
# ==========================================

from tensorflow.keras.datasets import imdb
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense

# Load IMDB Dataset
(X_train, Y_train), (X_test, Y_test) = imdb.load_data(num_words=10000)

# Padding Sequences
X_train = pad_sequences(X_train, maxlen=200)
X_test = pad_sequences(X_test, maxlen=200)

# Create Model
model = Sequential()

# Embedding Layer
model.add(Embedding(input_dim=10000, output_dim=128, input_length=200))

# LSTM Layer
model.add(LSTM(128))

# Output Layer
model.add(Dense(1, activation='sigmoid'))

# Compile Model
model.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

# Train Model
model.fit(
    X_train,
    Y_train,
    epochs=5,
    batch_size=64,
    validation_split=0.2
)

# Evaluate Model
loss, accuracy = model.evaluate(X_test, Y_test)
print("Accuracy:", accuracy)