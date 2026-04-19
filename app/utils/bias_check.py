from sqlalchemy.orm import Session
from app.database.models import Prediction

def check_bias(db: Session):
    """Compute bias score across all groups using overall fairness metrics."""
    fairness_data = analyze_fairness_metrics(db)
    return fairness_data.get("bias_score", 0.0)


def analyze_fairness_metrics(db: Session):
    """Analyze fairness metrics across different groups"""
    # Get all predictions
    predictions = db.query(Prediction).all()
    
    if not predictions:
        return {
            "total_predictions": 0,
            "bias_score": 0.0,
            "fairness_score": 1.0,
            "groups_analyzed": []
        }
    
    # Group by group field
    groups = {}
    for pred in predictions:
        group = getattr(pred, 'group', 'unknown')
        if group not in groups:
            groups[group] = []
        groups[group].append(pred.prediction)
    
    # Calculate fairness metrics
    group_rates = {}
    for group, preds in groups.items():
        positive_rate = sum(1 for p in preds if p > 0.5) / len(preds)
        group_rates[group] = positive_rate
    
    # Calculate bias as max difference from overall rate
    overall_rate = sum(p.prediction > 0.5 for p in predictions) / len(predictions)
    bias_score = max(abs(rate - overall_rate) for rate in group_rates.values()) if group_rates else 0.0
    
    # Fairness score (1 - bias_score, higher is better)
    fairness_score = max(0, 1 - bias_score)
    
    return {
        "total_predictions": len(predictions),
        "bias_score": bias_score,
        "fairness_score": fairness_score,
        "groups_analyzed": list(group_rates.keys()),
        "group_rates": group_rates
    }