# ==========================================
# PRACTICAL 10 : REAL TIME IMAGE CLASSIFICATION
# ==========================================

import tensorflow as tf
from tensorflow.keras.applications.mobilenet_v2 import MobileNetV2
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
from tensorflow.keras.applications.mobilenet_v2 import decode_predictions
from tensorflow.keras.preprocessing import image
import numpy as np

# Load Pretrained MobileNetV2 Model
model = MobileNetV2(weights='imagenet')

# ==========================================
# CHANGE ONLY IMAGE PATH
# ==========================================

img_path = '/content/test.jpg'

# Load Image
img = image.load_img(img_path, target_size=(224,224))

# Convert image to array
img_array = image.img_to_array(img)

# Expand Dimensions
img_array = np.expand_dims(img_array, axis=0)

# Preprocess Image
img_array = preprocess_input(img_array)

# Predict
predictions = model.predict(img_array)

# Decode Predictions
result = decode_predictions(predictions, top=3)[0]

print("\nPredictions:")
for item in result:
    print(item[1], "=>", item[2])