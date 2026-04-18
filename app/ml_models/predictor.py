import pickle
import numpy as np
from sklearn.linear_model import LogisticRegression

# Load or train model
model = LogisticRegression()
# Assume some training data
X_train = np.random.rand(100, 5)
y_train = np.random.randint(0, 2, 100)
model.fit(X_train, y_train)

def make_prediction(data):
    # Convert data to features
    features = np.array([data['feature1'], data['feature2'], data['feature3'], data['feature4'], data['feature5']])
    prediction = model.predict([features])[0]
    confidence = model.predict_proba([features])[0][prediction]
    return prediction, confidence