# AI Governance and Compliance Monitoring System

A comprehensive system for monitoring, auditing, and ensuring compliance of AI models in production. This system checks AI models for bias, drift, explainability, and regulatory compliance.

## 🎯 Core Features

### Monitoring & Detection
- **Real-time Prediction Logging**: Capture every prediction with full context
- **Bias Detection**: Monitor fairness across demographic groups
- **Model Drift Detection**: Identify changes in model behavior over time
- **Explainability**: Generate explanations for each prediction

### Governance & Compliance
- **Alert Management**: Get notified of compliance issues
- **Human Review Queue**: Cases pending human verification
- **Audit Reports**: Generate compliance and audit reports
- **Fairness Analytics**: Detailed fairness metrics by group

### User Interface
- **Dashboard**: Real-time metrics and visualizations
- **Prediction Interface**: Make predictions and see explanations
- **Bias Analysis**: Group-wise fairness metrics
- **Alert Center**: Manage and track alerts
- **Report Generator**: Export compliance reports

## 🏗️ Architecture

### Project Structure
```
├── app/
│   ├── database/
│   │   ├── __init__.py         # Database configuration
│   │   └── models.py           # SQLAlchemy models
│   ├── routes/
│   │   ├── auth.py             # Authentication endpoints
│   │   ├── prediction.py        # Prediction endpoints
│   │   ├── dashboard.py         # Dashboard endpoints
│   │   ├── alerts.py            # Alert management
│   │   └── reports.py           # Report generation
│   ├── utils/
│   │   ├── auth.py              # JWT and password utilities
│   │   ├── bias_check.py        # Bias detection logic
│   │   ├── drift_check.py       # Drift detection logic
│   │   ├── explainability.py    # Explainability utilities
│   │   └── alerts.py            # Alert creation and management
│   ├── ml_models/
│   │   ├── predictor.py         # Model predictions
│   │   └── train_model.py       # Model training
│   ├── templates/               # HTML templates
│   ├── static/                  # CSS and JavaScript
│   └── main.py                  # FastAPI application
├── ml_models/
│   ├── train_model.py           # ML model training
│   └── model.pkl                # Trained model (generated)
├── config.py                    # Configuration management
├── run.py                       # Setup and initialization script
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip or conda

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/sankeerthanakommu/Ai_governance.git
   cd Ai_governance
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize database**
   ```bash
   python run.py --init-db
   ```

5. **Create default users**
   ```bash
   python run.py --create-user
   ```

6. **Start the server**
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

7. **Access the application**
   - Open http://localhost:8000 in your browser
   - Login with:
     - Username: `admin`
     - Password: `admin123`

## 📝 Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# Database
DATABASE_URL=sqlite:///./ai_governance.db
# Or PostgreSQL: postgresql://user:password@localhost/ai_governance

# JWT
SECRET_KEY=your-secret-key-change-in-production
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Environment
DEBUG=True
ENVIRONMENT=development

# API
API_HOST=0.0.0.0
API_PORT=8000
```

### Database Setup

#### SQLite (Development)
```python
DATABASE_URL=sqlite:///./ai_governance.db
```

#### PostgreSQL (Production)
```python
DATABASE_URL=postgresql://user:password@localhost/ai_governance
```

## 🔐 Authentication

The system uses JWT (JSON Web Tokens) for authentication. 

### Default Users
- **Admin**: username=`admin`, password=`admin123`
- **Test User**: username=`test`, password=`test123`

### Creating New Users

```python
from app.database import SessionLocal
from app.database.models import User
from app.utils.auth import get_password_hash

db = SessionLocal()
user = User(
    username="newuser",
    hashed_password=get_password_hash("password123"),
    role="user"
)
db.add(user)
db.commit()
```

## 📊 Key Endpoints

### Authentication
- `POST /token` - Login and get JWT token
- `POST /register` - Register new user
- `GET /users/me` - Get current user info
- `POST /logout` - Logout

### Predictions
- `POST /api/predict` - Make a prediction with bias/drift checks
- `GET /api/predictions` - Get prediction history
- `GET /api/predictions/{id}` - Get specific prediction
- `PUT /api/predictions/{id}/actual` - Update actual result

### Monitoring
- `GET /dashboard` - Dashboard page
- `GET /api/dashboard-data` - Dashboard metrics (JSON)
- `GET /prediction` - Prediction input page
- `GET /history` - Prediction history

### Alerts
- `GET /api/alerts` - Get active alerts
- `GET /api/alerts/stats` - Alert statistics
- `POST /api/alerts/{id}/resolve` - Resolve alert
- `GET /alerts` - Alerts page

### Reports
- `GET /api/reports/audit` - Audit report
- `GET /api/reports/compliance` - Compliance report
- `GET /api/reports/summary` - Summary report
- `GET /api/reports/predictions` - Prediction report

## 🧪 Making Predictions

### Request Format
```json
{
    "feature1": 0.5,
    "feature2": 1.2,
    "feature3": -0.8,
    "feature4": 0.3,
    "feature5": 0.9,
    "group": "Group A"
}
```

### Example cURL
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

### Response
```json
{
    "prediction_id": 1,
    "prediction": 0.7234,
    "confidence": 0.92,
    "explanation": {
        "feature_importance": {
            "feature1": 0.25,
            "feature2": 0.35,
            ...
        },
        "decision_path": ["Model evaluated all features", ...]
    },
    "bias_score": 0.08,
    "drift_score": 0.05
}
```

## 📈 Using the Dashboard

The dashboard provides:
- Total predictions count
- Active alerts
- System accuracy
- Bias score
- Model drift score
- System health status
- Charts and visualizations

## 🔍 Bias Analysis

Monitor fairness across groups:
- View bias score for each demographic group
- Accuracy metrics per group
- Group representation percentage
- Get recommendations for improvement

## 🚨 Alert Management

The system generates alerts for:
- **High Bias**: When bias score exceeds threshold (15%)
- **Model Drift**: When model behavior changes significantly
- **Accuracy Issues**: Performance degradation
- **Compliance Violations**: Rule violations

### Alert Severity Levels
- **HIGH**: Immediate action required
- **MEDIUM**: Should be addressed soon
- **LOW**: Monitor and review

## 📋 Report Generation

### Available Reports
1. **Audit Report**: Comprehensive audit trail
2. **Compliance Report**: Regulatory compliance status
3. **Summary Report**: Executive summary
4. **Prediction Report**: Detailed prediction logs

### Report Contents
- Executive summary
- Key metrics
- Fairness analysis
- Drift detection results
- Alert statistics
- Recommendations

## 🤖 Machine Learning Model

### Current Model
- **Algorithm**: Logistic Regression
- **Input Features**: 5 numerical features
- **Output**: Binary classification (0 or 1)

### Training the Model
```bash
python ml_models/train_model.py
```

### Updating to Random Forest (Recommended)
```python
from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
```

## 🛠️ Development

### Running Tests
```bash
pytest -v
```

### Code Style
```bash
black app/
flake8 app/
```

### Database Migrations (with Alembic)
```bash
alembic init migrations
alembic revision --autogenerate -m "Add new model"
alembic upgrade head
```

## 🔒 Security Considerations

1. **Change SECRET_KEY** in production
2. **Use strong passwords** for users
3. **Enable HTTPS** in production
4. **Implement rate limiting**
5. **Set proper CORS policies**
6. **Use PostgreSQL** instead of SQLite in production
7. **Regular security audits**

## 📚 API Documentation

Once the server is running, view interactive API docs at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🐛 Troubleshooting

### Database Connection Error
```bash
# Check if DATABASE_URL is correct in .env
# For SQLite, ensure the directory exists
mkdir -p sqlite_db
```

### Port Already in Use
```bash
# Use a different port
uvicorn app.main:app --port 8001
```

### JWT Token Expired
```bash
# Logout and login again to get a new token
```

### Model Not Found
```bash
# Train the model first
python ml_models/train_model.py
```

## 📞 Support & Contribution

For issues, questions, or contributions:
1. Open an issue on GitHub
2. Create a pull request
3. Contact the development team

## 📄 License

This project is part of an academic/commercial governance framework.

## 👨‍💻 Authors

- Sankeerthanam Kommu
- AI Governance Team

## 🎓 Educational Use

This system demonstrates:
- FastAPI framework
- SQLAlchemy ORM
- Machine learning monitoring
- Fairness and bias detection
- JWT authentication
- Real-time dashboards
- Report generation

## 🚀 Future Enhancements

- [ ] Advanced auto-scaling
- [ ] Multi-model support
- [ ] Explainability with SHAP
- [ ] Fairness constraints
- [ ] GraphQL API
- [ ] Mobile app
- [ ] Real-time streaming
- [ ] Model A/B testing framework

---

**Last Updated**: April 2026  
**Version**: 1.0.0