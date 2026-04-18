# 🚀 AI Governance System - Complete Deployment Guide

## Project Overview

The **AI Governance and Compliance Monitoring System** is a production-ready application for monitoring AI models in production environments. It ensures fairness, transparency, and compliance through continuous monitoring, bias detection, drift analysis, and audit trails.

## ✨ Key Features

### Monitoring Capabilities
- **Real-time Predictions**: Capture every prediction with full context
- **Bias Detection**: Monitor fairness across demographic groups
- **Model Drift**: Track changes in model behavior over time
- **Explainability**: Generate human-readable explanations for each decision
- **Alert System**: Real-time notifications for compliance issues

### Governance Features
- **Human Review**: Queue for manual verification of predictions
- **Audit Reports**: Comprehensive compliance and audit reports
- **Alert Management**: Track and resolve compliance issues
- **User Authentication**: Secure JWT-based access control

### User Interface
- **Interactive Dashboard**: Real-time metrics and visualizations
- **Prediction Interface**: Test model with explanations
- **Fairness Analytics**: Group-wise performance metrics
- **Report Generator**: Export compliance documentation

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────┐
│                    Web Browser (UI)                      │
│  (Dashboard, Predictions, Reports, Alerts, Analysis)    │
└────────────────────┬────────────────────────────────────┘
                     │ (HTTP/HTTPS)
┌────────────────────▼────────────────────────────────────┐
│                  FastAPI Application                     │
│  ┌──────────────┬──────────────┬──────────────┐        │
│  │ Auth Routes  │ Prediction   │ Dashboard    │        │
│  │              │ Routes       │ Routes       │        │
│  └──────────────┴──────────────┴──────────────┘        │
│  ┌──────────────┬──────────────┐                       │
│  │ Alert Routes │ Report Routes│                       │
│  └──────────────┴──────────────┘                       │
│                                                         │
│  ┌──────────────────────────────────────────────┐     │
│  │           Business Logic Layer               │     │
│  │  Bias Detection │ Drift Detection │ Alerts   │     │
│  │  Explainability │ Fairness Analysis         │     │
│  └──────────────────────────────────────────────┘     │
└────────────────────┬────────────────────────────────────┘
                     │
         ┌───────────┼───────────┐
         │           │           │
    ┌────▼────┐ ┌───▼────┐  ┌──▼────┐
    │ Database│ │ML Model│  │Logging│
    │(SQLite) │ │(Pickle)│  │/Cache │
    └─────────┘ └────────┘  └───────┘
```

## 📦 Installation

### Option 1: Direct Installation (Development)

```bash
# 1. Clone repository
git clone https://github.com/sankeerthanakommu/Ai_governance.git
cd Ai_governance

# 2. Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Setup database
python run.py --init-db
python run.py --create-user

# 5. Start server
uvicorn app.main:app --reload
```

### Option 2: Docker (Recommended for Production)

```bash
# 1. With Docker Compose (includes PostgreSQL)
docker-compose up --build

# 2. Application will be at http://localhost:8000
```

### Option 3: Cloud Deployment (AWS/GCP/Azure)

```bash
# Build and push image
docker build -t ai-governance:latest .
docker push <your-registry>/ai-governance:latest

# Deploy using Kubernetes, CloudRun, or similar service
```

## 🔐 Configuration

### Environment Variables

Create `.env` file:

```env
# Development
DEBUG=True
ENVIRONMENT=development
DATABASE_URL=sqlite:///./ai_governance.db

# Production (PostgreSQL)
# DATABASE_URL=postgresql://user:pass@host:5432/dbname

# Security
SECRET_KEY=change-this-in-production

# API
API_HOST=0.0.0.0
API_PORT=8000
```

### Database Selection

**Development**: SQLite (included)
```env
DATABASE_URL=sqlite:///./ai_governance.db
```

**Production**: PostgreSQL
```env
DATABASE_URL=postgresql://user:password@localhost/ai_governance
```

## 🎯 Quick Start

### 1. Login
- URL: http://localhost:8000/login
- Username: `admin`
- Password: `admin123`

### 2. View Dashboard
- Metrics: Total predictions, accuracy, bias score, drift score
- Charts: Prediction trends, bias distribution, alert counts
- System Status: Health indicator

### 3. Make a Prediction
- Navigate to "Predict"
- Enter 5 numerical features
- Select demographic group
- View prediction with confidence, explanation, and alerts

### 4. Check Alerts
- See active alerts
- Filter by severity (high/medium/low)
- Mark cases as resolved

### 5. Generate Reports
- Audit report: Full compliance audit
- Compliance report: Regulatory compliance status
- Prediction report: Historical predictions
- Summary report: Executive dashboard

## 📊 API Endpoints

### Authentication
```
POST   /token              - Login (get JWT token)
POST   /register           - Register new user
GET    /users/me           - Get current user
```

### Predictions
```
POST   /api/predict        - Make prediction
GET    /api/predictions    - List predictions
GET    /api/predictions/{id} - Get prediction details
PUT    /api/predictions/{id}/actual - Update actual result
```

### Monitoring
```
GET    /dashboard          - Dashboard page
GET    /api/dashboard-data - Dashboard metrics (JSON)
GET    /prediction         - Prediction form page
GET    /history            - Prediction history page
```

### Alerts
```
GET    /api/alerts         - Get active alerts
GET    /api/alerts/stats   - Alert statistics
POST   /api/alerts/{id}/resolve - Resolve alert
```

### Reports
```
GET    /api/reports/audit      - Audit report
GET    /api/reports/compliance - Compliance report
GET    /api/reports/summary    - Summary report
GET    /api/reports/predictions - Prediction report
```

## 🔍 Understanding the Monitoring

### Bias Detection
Analyzes predictions across demographic groups to detect unfair patterns:
- **Metric**: Variance in prediction means across groups
- **Threshold**: Alert if bias_score > 15%
- **Action**: Review training data, retrain model, or adjust rules

### Model Drift Detection
Tracks changes in model behavior over time:
- **Metric**: Changes in prediction distribution week-over-week
- **Threshold**: Alert if drift_score > 15%
- **Action**: Retrain model, validate data quality

### Explainability
For each prediction, shows:
- **Feature Importance**: How much each feature affected the decision
- **Decision Path**: Step-by-step explanation of reasoning
- **Confidence**: Model's confidence in the prediction

## 📈 Customization

### Update Bias Threshold
Edit `config.py`:
```python
BIAS_THRESHOLD = 0.20  # 20% instead of 15%
```

### Add New Features
1. Update prediction form in `templates/prediction.html`
2. Update model input in `app/ml_models/predictor.py`
3. Retrain model if needed

### Change Model Algorithm
Edit `ml_models/train_model.py`:
```python
from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)
```

### Add New Demographic Groups
1. Update `routes/prediction.py` form
2. Modify `utils/bias_check.py` logic

## 🧪 Testing

### Unit Tests
```bash
pytest tests/ -v
```

### API Testing
```bash
# Get JWT token
TOKEN=$(curl -s -X POST "http://localhost:8000/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=admin123" | jq -r '.access_token')

# Make prediction
curl -X POST "http://localhost:8000/api/predict" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "feature1": 0.5, "feature2": 1.2, "feature3": -0.8,
    "feature4": 0.3, "feature5": 0.9, "group": "Group A"
  }'
```

## 🚨 Monitoring & Logging

### Enable Logging
```python
import logging
logging.basicConfig(level=logging.INFO)
```

### Check Logs
```bash
# View application logs
tail -f logs/app.log

# View database logs
tail -f logs/database.log
```

## 🔒 Security Best Practices

1. **Change SECRET_KEY** in production
2. **Use strong passwords** for all users
3. **Enable HTTPS** for all connections
4. **Set CORS properly** for your domain
5. **Use PostgreSQL** instead of SQLite in production
6. **Implement rate limiting** for API endpoints
7. **Regular security audits** of code
8. **Keep dependencies updated**

## 📊 Production Deployment Checklist

- [ ] Change DATABASE_URL to PostgreSQL
- [ ] Set DEBUG=False
- [ ] Change SECRET_KEY to strong random value
- [ ] Set ENVIRONMENT=production
- [ ] Configure CORS with your domain
- [ ] Set up SSL/TLS certificates
- [ ] Enable database backups
- [ ] Configure logging to file
- [ ] Set up monitoring/alerting
- [ ] Create admin accounts
- [ ] Test all features
- [ ] Document deployment steps

## 🐛 Troubleshooting

### Database Connection Error
```bash
# Check DATABASE_URL in .env
# For PostgreSQL, ensure user/database exists:
psql -U postgres -c "CREATE USER ai_gov WITH PASSWORD 'password';"
psql -U postgres -c "CREATE DATABASE ai_governance OWNER ai_gov;"
```

### Port Already in Use
```bash
# Use different port
uvicorn app.main:app --port 8001
```

### Module Import Errors
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

### JWT Token Errors
```bash
# Logout and login again
# Or clear localStorage in browser
```

## 📚 Additional Resources

- **API Docs**: http://localhost:8000/docs (Swagger)
- **Alternative Docs**: http://localhost:8000/redoc
- **README**: See README.md for detailed information
- **Setup Guide**: See SETUP.md for step-by-step setup

## 🤝 Support

For issues or questions:
1. Check the troubleshooting section
2. Review logs and error messages
3. Check database connection
4. Verify all dependencies installed
5. Create GitHub issue with details

## 📈 Future Enhancements

- [ ] Advanced SHAP explainability
- [ ] Multi-model support and comparison
- [ ] Automated model retraining
- [ ] Integration with MLflow
- [ ] Custom fairness constraints
- [ ] Real-time streaming predictions
- [ ] GraphQL API alternative
- [ ] Mobile application
- [ ] Kubernetes deployment configs
- [ ] A/B testing framework

## 📄 License & Attribution

This project is built for AI governance and compliance monitoring in production environments. It combines FastAPI, SQLAlchemy, Scikit-learn, and modern web technologies.

---

**Version**: 1.0.0  
**Last Updated**: April 2026  
**Status**: Production Ready ✅

For more details, visit the [GitHub Repository](https://github.com/sankeerthanakommu/Ai_governance)
