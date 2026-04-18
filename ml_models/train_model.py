import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import pickle
import os

def train_and_save_model():
    # Generate sample data
    np.random.seed(42)
    n_samples = 1000
    features = ['feature1', 'feature2', 'feature3', 'feature4', 'feature5']
    X = pd.DataFrame(np.random.randn(n_samples, 5), columns=features)
    y = (X.sum(axis=1) > 0).astype(int)  # Simple target

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

    # Train model
    model = LogisticRegression()
    model.fit(X_train, y_train)

    # Ensure directory exists
    os.makedirs('ml_models', exist_ok=True)

    # Save model
    with open('ml_models/model.pkl', 'wb') as f:
        pickle.dump(model, f)

    print("Model trained and saved.")

if __name__ == "__main__":
    train_and_save_model()