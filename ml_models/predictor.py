import pickle
import numpy as np
import os

def make_prediction(input_data: dict) -> tuple:
    """Make a prediction using the trained model."""
    try:
        # Load the model
        model_path = os.path.join(os.path.dirname(__file__), 'model.pkl')
        with open(model_path, 'rb') as f:
            model = pickle.load(f)

        # Extract features
        features = ['feature1', 'feature2', 'feature3', 'feature4', 'feature5']
        X = np.array([[input_data.get(f, 0.0) for f in features]])

        # Make prediction
        prediction_raw = model.predict(X)[0]
        
        # Convert to Python float
        prediction = float(prediction_raw)
        
        # Calculate confidence (simplified - using prediction probability if available)
        if hasattr(model, 'predict_proba'):
            confidence_raw = max(model.predict_proba(X)[0])
            confidence = float(confidence_raw)
        else:
            # For regression models, use a fixed confidence
            confidence = 0.8
        
        return prediction, confidence
    except Exception as e:
        raise Exception(f"Prediction failed: {str(e)}")


def get_model_info() -> dict:
    """Get information about the trained model."""
    try:
        model_path = os.path.join(os.path.dirname(__file__), 'model.pkl')
        if os.path.exists(model_path):
            return {
                "model_exists": True,
                "model_path": model_path,
                "model_size": os.path.getsize(model_path)
            }
        else:
            return {
                "model_exists": False,
                "error": "Model file not found. Please train the model first."
            }
    except Exception as e:
        return {
            "model_exists": False,
            "error": f"Failed to get model info: {str(e)}"
        }