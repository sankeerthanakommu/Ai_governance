from sqlalchemy.orm import Session
from app.database.models import Alert

def create_alert(db: Session, alert_type: str, message: str, severity: str):
    alert = Alert(type=alert_type, message=message, severity=severity)
    db.add(alert)
    db.commit()

def get_active_alerts(db: Session):
    """Get all active (unresolved) alerts"""
    return db.query(Alert).filter(Alert.resolved == False).all()

def get_alert_statistics(db: Session):
    """Get alert statistics"""
    total = db.query(Alert).count()
    active = db.query(Alert).filter(Alert.resolved == False).count()
    resolved = total - active
    
    # Count by severity
    severity_counts = {}
    for severity in ['low', 'medium', 'high', 'critical']:
        count = db.query(Alert).filter(Alert.severity == severity).count()
        severity_counts[severity] = count
    
def get_alert_statistics(db: Session):
    """Get alert statistics"""
    total = db.query(Alert).count()
    active = db.query(Alert).filter(Alert.resolved == False).count()
    resolved = total - active
    
    # Count by severity
    severity_counts = {}
    for severity in ['low', 'medium', 'high', 'critical']:
        count = db.query(Alert).filter(Alert.severity == severity).count()
        severity_counts[severity] = count
    
    return {
        "total_alerts": total,
        "active_alerts": active,
        "resolved_alerts": resolved,
        "severity_breakdown": severity_counts
    }

def resolve_alert(db: Session, alert_id: int):
    """Resolve an alert"""
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if alert:
        alert.resolved = True
        db.commit()
        return True
    return False