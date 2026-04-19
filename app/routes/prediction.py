from fastapi import APIRouter, Depends, HTTPException, Request, UploadFile, File
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.database import get_db
from app.database.models import Prediction
from app.ml_models.predictor import make_prediction
from app.utils.bias_check import check_bias
from app.utils.drift_check import check_drift
from app.utils.explainability import explain_prediction
from app.utils.alerts import create_alert
from fastapi.templating import Jinja2Templates
import os
import csv
import io
import json

router = APIRouter(prefix="/api", tags=["predictions"])

template_dir = os.path.join(os.path.dirname(__file__), '../templates')
templates = Jinja2Templates(directory=template_dir)

class PredictionInput(BaseModel):
    feature1: float
    feature2: float
    feature3: float
    feature4: float
    feature5: float
    user_id: int = 1
    group: str = "default"

@router.post("/predict")
async def predict(data: PredictionInput, db: Session = Depends(get_db)):
    """Make a prediction and log it."""
    try:
        # Convert to dict for prediction
        input_dict = data.dict()
        
        # Make prediction
        prediction, confidence = make_prediction(input_dict)
        
        # Log prediction
        pred = Prediction(
            input_data=str(input_dict),
            prediction=prediction,
            confidence=confidence,
            user_id=data.user_id,
            group=data.group,
            model_version="v1.0"
        )
        db.add(pred)
        db.commit()
        db.refresh(pred)
        
        # Check bias
        bias_score = float(check_bias(db))
        if bias_score > 0.15:  # Threshold
            create_alert(db, "bias", f"High bias detected: {bias_score:.2%}", "high")
        
        # Check drift
        drift_score = float(check_drift(db))
        if drift_score > 0.15:
            create_alert(db, "drift", f"Model drift detected: {drift_score:.2%}", "medium")
        
        # Explain
        explanation = explain_prediction(input_dict, prediction)
        
        return {
            "prediction_id": int(pred.id),
            "prediction": float(prediction),
            "confidence": float(confidence),
            "explanation": explanation,
            "bias_score": float(bias_score),
            "drift_score": float(drift_score)
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/predictions")
async def get_predictions(skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    """Get prediction history."""
    predictions = db.query(Prediction).order_by(Prediction.timestamp.desc()).offset(skip).limit(limit).all()
    
    return {
        "total": db.query(Prediction).count(),
        "predictions": [{
            "id": p.id,
            "prediction": p.prediction,
            "confidence": p.confidence,
            "actual": p.actual,
            "group": p.group,
            "timestamp": p.timestamp.isoformat() if p.timestamp else None
        } for p in predictions]
    }

@router.get("/predictions/{prediction_id}")
async def get_prediction(prediction_id: int, db: Session = Depends(get_db)):
    """Get specific prediction details."""
    pred = db.query(Prediction).filter(Prediction.id == prediction_id).first()
    if not pred:
        raise HTTPException(status_code=404, detail="Prediction not found")
    
    return {
        "id": pred.id,
        "input_data": pred.input_data,
        "prediction": pred.prediction,
        "confidence": pred.confidence,
        "actual": pred.actual,
        "group": pred.group,
        "timestamp": pred.timestamp.isoformat() if pred.timestamp else None
    }

@router.put("/predictions/{prediction_id}/actual")
async def update_actual_result(prediction_id: int, actual: float, db: Session = Depends(get_db)):
    """Update the actual result for a prediction (for later validation)."""
    pred = db.query(Prediction).filter(Prediction.id == prediction_id).first()
    if not pred:
        raise HTTPException(status_code=404, detail="Prediction not found")
    
    pred.actual = actual
    db.commit()
    
    return {"status": "updated", "prediction_id": prediction_id, "actual": actual}

@router.post("/predict/bulk")
async def predict_bulk(file: UploadFile = File(...), db: Session = Depends(get_db)):
    """Bulk prediction from CSV files."""
    try:
        if not file.filename.endswith('.csv'):
            raise HTTPException(status_code=400, detail="File must be CSV format")

        content = await file.read()
        csv_reader = csv.DictReader(io.StringIO(content.decode('utf-8')))

        results = []
        processed_count = 0
        error_count = 0

        for row in csv_reader:
            try:
                input_data = {
                    'feature1': float(row.get('feature1', 0.0)),
                    'feature2': float(row.get('feature2', 0.0)),
                    'feature3': float(row.get('feature3', 0.0)),
                    'feature4': float(row.get('feature4', 0.0)),
                    'feature5': float(row.get('feature5', 0.0)),
                    'user_id': int(row.get('user_id', 1)),
                    'group': row.get('group', 'default')
                }

                actual = row.get('actual')
                if actual is not None and actual != '':
                    actual = float(actual)
                else:
                    actual = None

                prediction, confidence = make_prediction(input_data)

                pred = Prediction(
                    input_data=json.dumps(input_data),
                    prediction=prediction,
                    confidence=confidence,
                    user_id=input_data['user_id'],
                    group=input_data['group'],
                    model_version="v1.0",
                    actual=actual
                )
                db.add(pred)
                db.commit()
                db.refresh(pred)

                results.append({
                    "row": processed_count + 1,
                    "prediction_id": pred.id,
                    "prediction": float(prediction),
                    "confidence": float(confidence),
                    "status": "success"
                })
                processed_count += 1
            except Exception as e:
                results.append({
                    "row": processed_count + error_count + 1,
                    "error": str(e),
                    "status": "error"
                })
                error_count += 1

        bias_score = float(check_bias(db))
        drift_score = float(check_drift(db))

        if bias_score > 0.15:
            create_alert(db, "bias", f"High bias detected after bulk upload: {bias_score:.2%}", "high")

        if drift_score > 0.15:
            create_alert(db, "drift", f"Model drift detected after bulk upload: {drift_score:.2%}", "medium")

        return {
            "total_processed": processed_count,
            "total_errors": error_count,
            "results": results,
            "governance_checks": {
                "bias_score": bias_score,
                "drift_score": drift_score
            }
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/predict/bulk-json")
async def predict_bulk_json(data: list, db: Session = Depends(get_db)):
    """Bulk prediction from JSON data."""
    try:
        results = []
        processed_count = 0
        error_count = 0
        
        for row in data:
            try:
                # Convert row to prediction input
                input_data = {
                    'feature1': float(row.get('feature1', 0.0)),
                    'feature2': float(row.get('feature2', 0.0)),
                    'feature3': float(row.get('feature3', 0.0)),
                    'feature4': float(row.get('feature4', 0.0)),
                    'feature5': float(row.get('feature5', 0.0)),
                    'user_id': int(row.get('user_id', 1)),
                    'group': row.get('group', 'default')
                }
                
                actual = row.get('actual')
                if actual is not None:
                    actual = float(actual)
                
                # Make prediction
                prediction, confidence = make_prediction(input_data)
                
                # Log prediction
                pred = Prediction(
                    input_data=json.dumps(input_data),
                    prediction=prediction,
                    confidence=confidence,
                    user_id=input_data['user_id'],
                    group=input_data['group'],
                    model_version="v1.0",
                    actual=actual
                )
                db.add(pred)
                db.commit()
                db.refresh(pred)
                
                results.append({
                    "index": processed_count + 1,
                    "prediction_id": pred.id,
                    "prediction": float(prediction),
                    "confidence": float(confidence),
                    "status": "success"
                })
                
                processed_count += 1
                
            except Exception as e:
                results.append({
                    "index": processed_count + error_count + 1,
                    "error": str(e),
                    "status": "error"
                })
                error_count += 1
        
        # Run governance checks after bulk processing
        bias_score = float(check_bias(db))
        drift_score = float(check_drift(db))
        
        if bias_score > 0.15:
            create_alert(db, "bias", f"High bias detected after bulk upload: {bias_score:.2%}", "high")
        
        if drift_score > 0.15:
            create_alert(db, "drift", f"Model drift detected after bulk upload: {drift_score:.2%}", "medium")
        
        return {
            "total_processed": processed_count,
            "total_errors": error_count,
            "results": results,
            "governance_checks": {
                "bias_score": bias_score,
                "drift_score": drift_score
            }
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))