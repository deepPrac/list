# ==========================================
# PRACTICAL 9 : ENSEMBLE LEARNING
# ==========================================

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import accuracy_score

# Load Dataset
iris = load_iris()
X = iris.data
Y = iris.target

# Split Dataset
X_train, X_test, Y_train, Y_test = train_test_split(
    X, Y, test_size=0.2, random_state=42
)

# Random Forest Model
rf_model = RandomForestClassifier(n_estimators=100)
rf_model.fit(X_train, Y_train)

# Predictions
rf_predictions = rf_model.predict(X_test)

# Accuracy
rf_accuracy = accuracy_score(Y_test, rf_predictions)
print("Random Forest Accuracy:", rf_accuracy)

# Gradient Boosting Model
gb_model = GradientBoostingClassifier(n_estimators=100)
gb_model.fit(X_train, Y_train)

# Predictions
gb_predictions = gb_model.predict(X_test)

# Accuracy
gb_accuracy = accuracy_score(Y_test, gb_predictions)
print("Gradient Boosting Accuracy:", gb_accuracy)