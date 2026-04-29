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
    
    # Group predictions by demographic group
    groups = {}
    for pred in predictions:
        group = pred.group or "Unknown"
        groups.setdefault(group, []).append(pred.prediction)
    
    # Calculate overall positive prediction rate
    overall_rate = sum(p.prediction > 0.5 for p in predictions) / len(predictions)
    
    group_stats = []
    group_rates = {}
    group_counts = {}
    for group, preds in groups.items():
        count = len(preds)
        positive_rate = sum(1 for p in preds if p > 0.5) / count
        deviation = abs(positive_rate - overall_rate)
        if deviation <= 0.05:
            status = "Fair"
        elif deviation <= 0.15:
            status = "Monitor"
        else:
            status = "Biased"
        group_stats.append({
            "name": group,
            "positive_rate": positive_rate,
            "count": count,
            "deviation": deviation,
            "status": status,
        })
        group_rates[group] = positive_rate
        group_counts[group] = count
    
    group_stats.sort(key=lambda g: g["count"], reverse=True)
    bias_score = max((stats["deviation"] for stats in group_stats), default=0.0)
    
    # Fairness score (1 - bias_score, higher is better)
    fairness_score = max(0, 1 - bias_score)
    
    return {
        "total_predictions": len(predictions),
        "bias_score": bias_score,
        "fairness_score": fairness_score,
        "groups_analyzed": list(group_rates.keys()),
        "group_rates": group_rates,
        "group_counts": group_counts,
        "group_stats": group_stats
    }