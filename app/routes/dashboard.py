from collections import defaultdict
from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from app.database import get_db
from app.database.models import Prediction, Alert
from app.utils.bias_check import check_bias, analyze_fairness_metrics
from app.utils.drift_check import check_drift, get_drift_analysis
from app.utils.alerts import get_active_alerts, get_alert_statistics
from fastapi.templating import Jinja2Templates
import os

router = APIRouter()
template_dir = os.path.join(os.path.dirname(__file__), '../templates')
templates = Jinja2Templates(directory=template_dir)

@router.get("/", response_class=HTMLResponse)
async def home(request: Request, db: Session = Depends(get_db)):
    """Home page."""
    return templates.TemplateResponse("home.html", {"request": request})

@router.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request, db: Session = Depends(get_db)):
    """Dashboard page with metrics."""
    try:
        total_predictions = db.query(Prediction).count()
        total_alerts = db.query(Alert).count()
        active_alerts = db.query(Alert).filter(Alert.resolved == False).count()
        
        all_predictions = db.query(Prediction).order_by(Prediction.timestamp.desc()).all()
        
        valid_predictions = [p for p in all_predictions if p.actual is not None]
        accuracy = None
        if valid_predictions:
            correct = sum(1 for p in valid_predictions if abs(p.prediction - p.actual) < 0.5)
            accuracy = (correct / len(valid_predictions)) * 100
        
        bias_score = check_bias(db)
        drift_score = check_drift(db)
        
        dashboard_data = {
            "request": request,
            "total_predictions": total_predictions,
            "total_alerts": total_alerts,
            "active_alerts": active_alerts,
            "accuracy": round(accuracy, 2) if accuracy is not None else None,
            "bias_score": round(bias_score * 100, 2),
            "drift_score": round(drift_score * 100, 2),
            "system_status": "Healthy" if active_alerts < 5 else "Warning"
        }
        
        return templates.TemplateResponse("dashboard.html", dashboard_data)
    except Exception as e:
        return templates.TemplateResponse("error.html", {"request": request, "error": str(e)})

@router.get("/api/dashboard-data")
async def dashboard_data(db: Session = Depends(get_db)):
    """API endpoint for dashboard data."""
    try:
        total_predictions = db.query(Prediction).count()
        active_alerts = db.query(Alert).filter(Alert.resolved == False).count()
        
        recent_preds = db.query(Prediction).order_by(Prediction.timestamp.desc()).limit(100).all()
        
        valid_predictions = [p for p in recent_preds if p.actual is not None]
        accuracy = None
        if valid_predictions:
            correct = sum(1 for p in valid_predictions if abs(p.prediction - p.actual) < 0.5)
            accuracy = (correct / len(valid_predictions)) * 100

        prediction_counts = defaultdict(int)
        for pred in recent_preds:
            date_label = pred.timestamp.date().isoformat() if pred.timestamp else 'Unknown'
            prediction_counts[date_label] += 1

        prediction_history = {
            "labels": list(sorted(prediction_counts.keys())),
            "values": [prediction_counts[label] for label in sorted(prediction_counts.keys())]
        }
        
        bias_score = check_bias(db)
        drift_score = check_drift(db)
        alert_stats = get_alert_statistics(db)
        
        return {
            "total_predictions": total_predictions,
            "active_alerts": active_alerts,
            "accuracy": round(accuracy, 2) if accuracy is not None else None,
            "bias_score": round(bias_score, 4),
            "drift_score": round(drift_score, 4),
            "alert_stats": alert_stats,
            "prediction_history": prediction_history,
            "system_status": "Healthy" if active_alerts < 5 else "Warning"
        }
    except Exception as e:
        return {"error": str(e)}

@router.get("/prediction", response_class=HTMLResponse)
async def prediction_page(request: Request, db: Session = Depends(get_db)):
    """Prediction input page."""
    return templates.TemplateResponse("prediction.html", {"request": request})

@router.get("/history", response_class=HTMLResponse)
async def history_page(request: Request, db: Session = Depends(get_db)):
    """Prediction history page."""
    predictions = db.query(Prediction).order_by(Prediction.timestamp.desc()).limit(100).all()
    
    pred_data = [{
        "id": p.id,
        "prediction": p.prediction,
        "confidence": p.confidence,
        "actual": p.actual,
        "timestamp": p.timestamp.isoformat() if p.timestamp else None
    } for p in predictions]
    
    return templates.TemplateResponse("history.html", {
        "request": request,
        "predictions": pred_data
    })

@router.get("/bias-analysis", response_class=HTMLResponse)
async def bias_analysis_page(request: Request, db: Session = Depends(get_db)):
    """Bias analysis page."""
    fairness = analyze_fairness_metrics(db)
    
    return templates.TemplateResponse("bias_analysis.html", {
        "request": request,
        "fairness_data": fairness
    })

@router.get("/alerts", response_class=HTMLResponse)
async def alerts_page(request: Request, db: Session = Depends(get_db)):
    """Alerts page."""
    active_alerts = get_active_alerts(db)
    alert_stats = get_alert_statistics(db)
    
    return templates.TemplateResponse("alerts.html", {
        "request": request,
        "alerts": active_alerts,
        "stats": alert_stats
    })

@router.get("/human-review", response_class=HTMLResponse)
async def human_review_page(request: Request, db: Session = Depends(get_db)):
    """Human review page."""
    return templates.TemplateResponse("human_review.html", {"request": request})

@router.get("/reports", response_class=HTMLResponse)
async def reports_page(request: Request, db: Session = Depends(get_db)):
    """Reports page."""
    return templates.TemplateResponse("reports.html", {"request": request})