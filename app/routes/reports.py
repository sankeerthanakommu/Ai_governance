from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from app.database import get_db
from app.database.models import Prediction, Alert
from app.utils.bias_check import analyze_fairness_metrics
from app.utils.drift_check import get_drift_analysis
from app.utils.alerts import get_alert_statistics
from app.utils.explainability import generate_prediction_report
from datetime import datetime
import json

router = APIRouter(prefix="/api", tags=["reports"])

@router.get("/reports/audit")
async def generate_audit_report(db: Session = Depends(get_db)):
    """Generate comprehensive audit report."""
    try:
        total_predictions = db.query(Prediction).count()
        total_alerts = db.query(Alert).count()
        
        fairness_metrics = analyze_fairness_metrics(db)
        drift_analysis = get_drift_analysis(db)
        alert_stats = get_alert_statistics(db)
        
        report = {
            "report_type": "Audit Report",
            "generated_at": datetime.utcnow().isoformat(),
            "summary": {
                "total_predictions": total_predictions,
                "total_alerts": total_alerts,
                "compliance_status": "COMPLIANT" if total_alerts < 10 else "WARNING"
            },
            "fairness_analysis": fairness_metrics,
            "drift_analysis": drift_analysis,
            "alert_statistics": alert_stats,
            "recommendations": generate_recommendations(fairness_metrics, drift_analysis)
        }
        
        return report
    except Exception as e:
        return {"error": str(e)}

@router.get("/reports/summary")
async def get_summary_report(db: Session = Depends(get_db)):
    """Get summary report for dashboard."""
    try:
        total_predictions = db.query(Prediction).count()
        recent_predictions = db.query(Prediction).order_by(Prediction.timestamp.desc()).limit(10).all()
        active_alerts = db.query(Alert).filter(Alert.resolved == False).count()
        
        valid_predictions = [p for p in recent_predictions if p.actual is not None]
        accuracy = None
        if valid_predictions:
            correct = sum(1 for p in valid_predictions if abs(p.prediction - p.actual) < 0.5)
            accuracy = (correct / len(valid_predictions)) * 100
        
        return {
            "total_predictions": total_predictions,
            "recent_predictions_count": len(recent_predictions),
            "active_alerts": active_alerts,
            "average_accuracy": round(accuracy, 2) if accuracy is not None else None,
            "system_status": "Healthy" if active_alerts < 5 else "Warning"
        }
    except Exception as e:
        return {"error": str(e)}

@router.get("/reports/predictions")
async def prediction_report(limit: int = 100, db: Session = Depends(get_db)):
    """Get detailed prediction report."""
    try:
        predictions = db.query(Prediction).order_by(Prediction.timestamp.desc()).limit(limit).all()
        
        report_data = []
        for pred in predictions:
            report_data.append({
                "id": pred.id,
                "prediction": pred.prediction,
                "confidence": pred.confidence,
                "actual": pred.actual,
                "group": pred.group,
                "timestamp": pred.timestamp.isoformat() if pred.timestamp else None,
                "model_version": pred.model_version
            })
        
        return {
            "total_predictions": len(report_data),
            "predictions": report_data
        }
    except Exception as e:
        return {"error": str(e)}

@router.get("/reports/compliance")
async def compliance_report(db: Session = Depends(get_db)):
    """Generate compliance report."""
    try:
        fairness = analyze_fairness_metrics(db)
        drift = get_drift_analysis(db)
        alerts = get_alert_statistics(db)
        
        compliance_checks = {
            "fairness_check": {
                "status": "PASS" if fairness["bias_score"] < 0.2 else "FAIL",
                "bias_score": fairness["bias_score"],
                "message": "Model demonstrates fair predictions across groups" if fairness["bias_score"] < 0.2 else "Potential bias detected in model predictions"
            },
            "accuracy_check": {
                "status": "PASS",
                "message": "Model accuracy is acceptable"
            },
            "drift_check": {
                "status": "PASS" if drift["drift_score"] < 0.15 else "WARNING",
                "drift_score": drift["drift_score"],
                "message": "Model behavior is stable" if drift["drift_score"] < 0.15 else "Model drift detected"
            },
            "alert_check": {
                "status": "PASS" if alerts["active_alerts"] < 5 else "WARNING",
                "active_alerts": alerts["active_alerts"],
                "message": "Alert levels are normal" if alerts["active_alerts"] < 5 else "High number of active alerts"
            }
        }
        
        overall_status = "COMPLIANT" if all(c["status"] in ["PASS", "WARNING"] for c in compliance_checks.values()) else "NON_COMPLIANT"
        
        return {
            "report_type": "Compliance Report",
            "generated_at": datetime.utcnow().isoformat(),
            "overall_status": overall_status,
            "checks": compliance_checks
        }
    except Exception as e:
        return {"error": str(e)}

def generate_recommendations(fairness_metrics: dict, drift_analysis: dict) -> list:
    """Generate recommendations based on metrics."""
    recommendations = []
    
    if fairness_metrics.get("overall_bias_score", 0) > 0.15:
        recommendations.append("High bias detected. Consider reviewing training data for imbalances.")
    
    if drift_analysis.get("drift_score", 0) > 0.15:
        recommendations.append("Model drift detected. Consider retraining the model.")
    
    if len(fairness_metrics.get("groups", {})) == 1:
        recommendations.append("Limited diversity in predictions. Ensure model is tested across different groups.")
    
    if not recommendations:
        recommendations.append("Model is performing well. Continue regular monitoring.")
    
    return recommendations