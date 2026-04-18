from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.database.models import Alert
from app.utils.alerts import get_active_alerts, resolve_alert, get_alert_statistics

router = APIRouter(prefix="/api", tags=["alerts"])

@router.get("/alerts")
async def get_alerts(db: Session = Depends(get_db)):
    """Get all active alerts."""
    alerts = get_active_alerts(db, limit=50)
    return {"alerts": alerts, "count": len(alerts)}

@router.get("/alerts/stats")
async def alert_stats(db: Session = Depends(get_db)):
    """Get alert statistics."""
    stats = get_alert_statistics(db)
    return stats

@router.post("/alerts/{alert_id}/resolve")
async def resolve_alert_endpoint(alert_id: int, db: Session = Depends(get_db)):
    """Resolve an alert."""
    success = resolve_alert(db, alert_id)
    if not success:
        raise HTTPException(status_code=404, detail="Alert not found")
    return {"status": "resolved", "alert_id": alert_id}

@router.get("/alerts/severity/{severity}")
async def get_alerts_by_severity(severity: str, db: Session = Depends(get_db)):
    """Get alerts by severity level (high, medium, low)."""
    alerts = db.query(Alert).filter(Alert.severity == severity).order_by(Alert.timestamp.desc()).all()
    return {
        "severity": severity,
        "alerts": [{
            "id": a.id,
            "type": a.type,
            "message": a.message,
            "timestamp": a.timestamp.isoformat() if a.timestamp else None,
            "resolved": a.resolved
        } for a in alerts]
    }

@router.get("/alerts/type/{alert_type}")
async def get_alerts_by_type(alert_type: str, db: Session = Depends(get_db)):
    """Get alerts by type (bias, drift, etc.)."""
    alerts = db.query(Alert).filter(Alert.type == alert_type).order_by(Alert.timestamp.desc()).all()
    return {
        "type": alert_type,
        "alerts": [{
            "id": a.id,
            "severity": a.severity,
            "message": a.message,
            "timestamp": a.timestamp.isoformat() if a.timestamp else None,
            "resolved": a.resolved
        } for a in alerts]
    }