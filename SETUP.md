# AI Governance System - Setup & Getting Started Guide

## 📦 Installation & Setup

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Initialize Database
```bash
python run.py --init-db
```

### Step 3: Create Default Users
```bash
python run.py --create-user
```

### Step 4: Start the Server
```bash
uvicorn app.main:app --reload
```

Access at: http://localhost:8000

## 🔑 Credentials

### Admin Account
- **Username**: admin
- **Password**: admin123
- **Role**: admin

### Test Account
- **Username**: test
- **Password**: test123
- **Role**: user

## 🎯 Quick Tour

### 1. Dashboard
- View real-time metrics
- See active alerts
- Monitor model performance
- Check system health

### 2. Make Predictions
- Input 5 numerical features
- See prediction with confidence
- View explanation
- Check for bias/drift

### 3. View History
- See all past predictions
- Filter by group
- Update actual values for validation

### 4. Analyze Bias
- Check fairness by group
- See accuracy per group
- Get recommendations

### 5. Monitor Alerts
- View active alerts
- Filter by severity/type
- Mark alerts as resolved

### 6. Generate Reports
- Audit reports
- Compliance reports
- Prediction reports
- Export to PDF

## 🔧 Configuration

### Environment Variables (.env)
```env
DEBUG=True
DATABASE_URL=sqlite:///./ai_governance.db
SECRET_KEY=dev-secret-key-change-in-production-12345
ENVIRONMENT=development
API_HOST=0.0.0.0
API_PORT=8000
```

### Database Models
- **User**: Login credentials and roles
- **Prediction**: All predictions with features and results
- **Alert**: System alerts and notifications

## 📊 API Usage Examples

### Login
```bash
curl -X POST "http://localhost:8000/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=admin123"
```

### Make Prediction
```bash
curl -X POST "http://localhost:8000/api/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "feature1": 0.5,
    "feature2": 1.2,
    "feature3": -0.8,
    "feature4": 0.3,
    "feature5": 0.9,
    "group": "Group A"
  }'
```

### Get Dashboard Data
```bash
curl "http://localhost:8000/api/dashboard-data"
```

### Get Alerts
```bash
curl "http://localhost:8000/api/alerts"
```

## 🚨 Monitoring Thresholds

- **Bias Alert**: Score > 15%
- **Drift Alert**: Score > 15%
- **High Priority Alert**: Multiple issues detected

## 📈 Key Metrics

- **Total Predictions**: Count of all predictions
- **Accuracy**: Percentage of correct predictions
- **Bias Score**: Fairness score (0-100%)
- **Drift Score**: Model behavior change (0-100%)
- **Active Alerts**: Number of unresolved alerts

## 🔍 Advanced Features

### Bias Detection by Group
The system tracks predictions per demographic group and calculates:
- Group representation
- Group accuracy
- Prediction variance

### Model Drift Detection
Compares model behavior over time periods:
- Weekly prediction patterns
- Mean prediction changes
- Standard deviation shifts

### Explainability
For each prediction shows:
- Feature importance
- Decision path
- Confidence factors

## 🛠️ Customization

### Add New Demographic Groups
1. Update feature selection in prediction form
2. Modify bias_check.py to include new group column

### Change Model Threshold
Edit in `config.py`:
```python
BIAS_THRESHOLD = 0.15  # Change this
DRIFT_THRESHOLD = 0.15
```

### Customize Alert Thresholds
Modify `/api/predict` endpoint in routes/prediction.py

## 📁 Project Structure Quick Reference

```
app/
├── database/        # DB models and connection
├── routes/          # API endpoints
├── templates/       # HTML pages  
├── static/          # CSS and JS
├── utils/           # Helper functions
├── ml_models/       # Model predictions
└── main.py          # FastAPI app

ml_models/
├── train_model.py   # Model training
└── model.pkl        # Trained model
```

## ✅ Verification Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment activated
- [ ] Dependencies installed
- [ ] Database initialized
- [ ] Default users created
- [ ] Server running on port 8000
- [ ] Can login with admin/admin123
- [ ] Dashboard loads
- [ ] Can make predictions

## 🆘 Troubleshooting

### Issue: "No such table" error
```bash
# Solution: Reinitialize database
python run.py --init-db
```

### Issue: "Address already in use"
```bash
# Solution: Use different port
uvicorn app.main:app --port 8001
```

### Issue: "ModuleNotFoundError"
```bash
# Solution: Ensure dependencies installed
pip install -r requirements.txt
```

### Issue: Template not found
```python
# Check app/templates directory exists and has all HTML files
# Templates needed: base.html, login.html, dashboard.html, etc.
```

## 📚 Documentation

- API Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- README: See README.md

## 🎓 Learning Outcomes

After using this system, you'll understand:
- FastAPI framework
- SQLAlchemy ORM usage
- JWT authentication
- AI model monitoring
- Bias and fairness detection
- Model drift detection
- Dashboard development
- Report generation

## 🤝 Support

For issues:
1. Check troubleshooting section
2. Review logs in terminal
3. Check database connection
4. Verify all files are present

---

Ready to get started? Run: `python run.py --help`
