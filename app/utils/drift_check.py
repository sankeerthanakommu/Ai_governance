from sqlalchemy.orm import Session
from app.database.models import Prediction
import numpy as np

def check_drift(db: Session):
    # Drift check: compare the mean of earlier and later predictions
    predictions = db.query(Prediction).order_by(Prediction.timestamp).all()
    if len(predictions) < 2:
        return 0.0

    mid = len(predictions) // 2
    old_preds = predictions[:mid]
    recent_preds = predictions[mid:]
    if not old_preds or not recent_preds:
        return 0.0

    old_mean = np.mean([p.prediction for p in old_preds])
    recent_mean = np.mean([p.prediction for p in recent_preds])
    return abs(recent_mean - old_mean)

def get_drift_analysis(db: Session):
    """Get detailed drift analysis"""
    predictions = db.query(Prediction).order_by(Prediction.timestamp).all()
    
    if len(predictions) < 2:
        return {
            "drift_score": 0.0,
            "analysis": "Insufficient data for drift analysis",
            "total_predictions": len(predictions)
        }
    
    # Split into recent and old
    mid = len(predictions) // 2
    old_preds = predictions[:mid]
    recent_preds = predictions[mid:]
    
    old_mean = np.mean([p.prediction for p in old_preds])
    recent_mean = np.mean([p.prediction for p in recent_preds])
    drift_score = abs(recent_mean - old_mean)
    
    return {
        "drift_score": drift_score,
        "old_mean": old_mean,
        "recent_mean": recent_mean,
        "analysis": f"Drift detected: {drift_score:.3f}",
        "total_predictions": len(predictions)
    }