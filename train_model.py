# train_model.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib

# Load data
data = pd.read_csv("data.csv")

X = data[['speed_kmph','distance_to_signal_m','brake_distance_m','driver_alertness','weather']]
y = data['risk']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1)

# Train model
model = LogisticRegression()
model.fit(X_train, y_train)

# Evaluate
pred = model.predict(X_test)
acc = accuracy_score(y_test, pred)
print(f" Model trained successfully! Accuracy: {acc*100:.2f}%")

# Save model
joblib.dump(model, "model.joblib")
print(" Model saved as model.joblib")