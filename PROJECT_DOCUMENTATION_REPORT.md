# AI Governance and Compliance Monitoring System
## Complete Project Documentation Report

**Project Name:** AI Governance and Compliance Monitoring System  
**Version:** 1.0.0  
**Author:** Sankeerthanam Kommu & AI Governance Team  
**Last Updated:** 2026-04-29  
**Status:** Active Development

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [Project Overview](#project-overview)
3. [Architecture & Technical Stack](#architecture--technical-stack)
4. [Core Features](#core-features)
5. [System Architecture](#system-architecture)
6. [Database Schema](#database-schema)
7. [API Documentation](#api-documentation)
8. [Installation & Setup](#installation--setup)
9. [Configuration Guide](#configuration-guide)
10. [Development Guide](#development-guide)
11. [Deployment](#deployment)
12. [Monitoring & Maintenance](#monitoring--maintenance)
13. [Security Considerations](#security-considerations)
14. [Troubleshooting](#troubleshooting)
15. [Future Roadmap](#future-roadmap)

---

## Executive Summary

The **AI Governance and Compliance Monitoring System** is a comprehensive platform designed to monitor, audit, and ensure compliance of AI models in production environments. The system provides real-time monitoring for bias detection, model drift detection, explainability, and regulatory compliance management.

### Key Highlights:
- **Real-time Monitoring**: Captures and analyzes every prediction
- **Bias Detection**: Monitors fairness across demographic groups
- **Drift Detection**: Identifies changes in model behavior over time
- **Compliance Management**: Generates audit and compliance reports
- **User-Friendly Dashboard**: Intuitive interface for monitoring and analysis
- **Scalable Architecture**: Built with FastAPI for high performance

---

## Project Overview

### Purpose
The system addresses the growing need for AI governance and compliance in enterprise environments. It ensures that deployed AI models maintain fairness, transparency, and regulatory compliance while providing visibility into model behavior and decision-making processes.

### Use Cases
1. **Fairness Monitoring**: Ensure predictions are unbiased across demographic groups
2. **Regulatory Compliance**: Meet GDPR, AI Act, and other compliance requirements
3. **Model Drift Detection**: Identify when models deviate from training behavior
4. **Audit Trails**: Maintain comprehensive logs for compliance audits
5. **Risk Management**: Proactive alerts for compliance violations
6. **Explainability**: Understand why models make specific predictions

### Business Value
- Reduce compliance violations and associated penalties
- Build trust through transparent AI systems
- Early detection of model degradation
- Compliance documentation automation
- Risk mitigation through real-time monitoring

---

## Architecture & Technical Stack

### Tech Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| **Web Framework** | FastAPI | 0.115.0 |
| **ASGI Server** | Uvicorn | 0.24.0 |
| **ORM** | SQLAlchemy | 2.0.23 |
| **Database** | SQLite (dev) / PostgreSQL (prod) | Latest |
| **ML Framework** | scikit-learn | 1.3.2 |
| **Data Processing** | pandas, numpy | 2.1.4, 1.26.2 |
| **Explainability** | SHAP | 0.44.1 |
| **Fairness** | fairlearn | 0.9.0 |
| **Drift Detection** | alibi-detect | 0.12.0 |
| **Authentication** | python-jose, passlib | 3.3.0, 1.7.4 |
| **Frontend Template** | Jinja2 | 3.1.2 |
| **Environment Management** | python-dotenv | 1.0.0 |

### Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                         Frontend Layer                        │
│  (HTML/CSS/JavaScript - Dashboard, Reports, Predictions)     │
└────────────────────┬────────────────────────────────────────┘
                     │
┌─────────────────────▼─────────────────────────────────────────┐
│                    FastAPI Application Layer                   │
├───────────────────────────────────────────────────────────────┤
│  Routes:                                                       │
│  ├── auth.py (Authentication, JWT)                           │
│  ├── prediction.py (Make predictions, bias/drift checks)     │
│  ├── dashboard.py (Metrics, visualizations)                  │
│  ├── alerts.py (Alert management)                            │
│  └── reports.py (Report generation)                          │
└────────────────┬──────────────────────────────────────────────┘
                 │
┌────────────────▼───────────────────────────────────────────────┐
│                   Business Logic Layer                          │
├───────────────────────────────────────────────────────────────┤
│  Utils:                                                        │
│  ├── auth.py (JWT, password hashing)                         │
│  ├── bias_check.py (Fairness metrics)                        │
│  ├── drift_check.py (Drift detection)                        │
│  ├── explainability.py (Feature importance)                  │
│  └── alerts.py (Alert creation/management)                   │
│                                                                │
│  ML Models:                                                    │
│  ├── predictor.py (Model predictions)                        │
│  └── train_model.py (Model training)                         │
└────────────────┬──────────────────────────────────────────────┘
                 │
┌────────────────▼───────────────────────────────────────────────┐
│                   Data Access Layer                            │
├───────────────────────────────────────────────────────────────┤
│  Database Models (SQLAlchemy):                                │
│  ├── User (Authentication)                                   │
│  ├── Prediction (Prediction logs)                            │
│  └── Alert (Alerts)                                          │
└────────────────┬──────────────────────────────────────────────┘
                 │
┌────────────────▼───────────────────────────────────────────────┐
│                    Database Layer                              │
│  SQLite (Development) / PostgreSQL (Production)                │
└───────────────────────────────────────────────────────────────┘
```

---

## Core Features

### 1. Real-Time Prediction Logging
- **Functionality**: Every prediction is captured with full context
- **Captured Data**: Input features, prediction value, confidence score
- **User Info**: Associated user ID and demographic group
- **Timestamp**: Precise timestamp for audit trails
- **Model Version**: Track which model version made the prediction

### 2. Bias Detection System
- **Fairness Metrics**: Calculates bias score across demographic groups
- **Group Analysis**: Analyzes positive prediction rates per group
- **Deviation Tracking**: Monitors deviation from overall prediction rates
- **Status Classification**: Fair, Monitor, or Biased status per group
- **Threshold Alerts**: Generates alerts when bias exceeds 15%

**Implementation Details:**
```python
- Analyzes predictions grouped by demographic groups
- Calculates positive prediction rate (predictions > 0.5) per group
- Compares against overall positive rate
- Deviation ≤ 5% = Fair
- Deviation 5-15% = Monitor
- Deviation > 15% = Biased
```

### 3. Model Drift Detection
- **Behavior Change Monitoring**: Detects changes in model predictions over time
- **Statistical Analysis**: Compares prediction distributions across time periods
- **Threshold Alerts**: Generates alerts when drift exceeds threshold
- **Time Series Analysis**: Tracks patterns over weeks and months
- **Drift Scoring**: Quantifies degree of drift (0-1 scale)

### 4. Explainability Engine
- **Feature Importance**: Shows which features influenced each prediction
- **Decision Path**: Explains the reasoning behind predictions
- **Confidence Factors**: Indicates confidence level in predictions
- **Visual Explanations**: Generates visualizations for interpretation

### 5. Alert Management System
- **Alert Types**: Bias, Drift, Accuracy, Compliance violations
- **Severity Levels**: HIGH, MEDIUM, LOW
- **Smart Alerting**: Avoids duplicate alerts
- **Resolution Tracking**: Marks alerts as resolved
- **Historical Records**: Maintains audit trail of all alerts

**Alert Triggers:**
| Condition | Severity | Type |
|-----------|----------|------|
| Bias Score > 15% | HIGH | Bias |
| Drift Score > 15% | HIGH | Drift |
| Accuracy < 80% | MEDIUM | Accuracy |
| Multiple issues | HIGH | Compliance |

### 6. Audit & Compliance Reports
- **Audit Report**: Comprehensive audit trail with timestamps
- **Compliance Report**: Regulatory compliance status
- **Summary Report**: Executive summary of metrics
- **Prediction Report**: Detailed prediction logs
- **Export Formats**: PDF, JSON exports available

### 7. User Interface Components
- **Dashboard**: Real-time metrics and KPIs
- **Prediction Interface**: Input features and receive predictions
- **Bias Analysis Page**: Group-wise fairness metrics
- **Alert Center**: Manage and track alerts
- **Report Generator**: Create and export reports

---

## System Architecture

### Directory Structure

```
Ai_governance/
├── app/
│   ├── __init__.py
│   ├── main.py                      # FastAPI application setup
│   │
│   ├── database/
│   │   ├── __init__.py              # Database connection setup
│   │   └── models.py                # SQLAlchemy models (User, Prediction, Alert)
│   │
│   ├── routes/                      # API endpoints
│   │   ├── __init__.py
│   │   ├── auth.py                  # Authentication endpoints
│   │   ├── prediction.py            # Prediction endpoints with bias/drift checks
│   │   ├── dashboard.py             # Dashboard data endpoints
│   │   ├── alerts.py                # Alert management endpoints
│   │   └── reports.py               # Report generation endpoints
│   │
│   ├── utils/                       # Utility functions
│   │   ├── __init__.py
│   │   ├── auth.py                  # JWT and password utilities
│   │   ├── bias_check.py            # Bias detection and fairness analysis
│   │   ├── drift_check.py           # Model drift detection
│   │   ├── explainability.py        # Feature importance and explanations
│   │   └── alerts.py                # Alert creation and management
│   │
│   ├── ml_models/
│   │   ├── __init__.py
│   │   └── predictor.py             # Model prediction interface
│   │
│   ├── templates/                   # HTML templates (Jinja2)
│   │   ├── base.html                # Base template
│   │   ├── login.html               # Login page
│   │   ├── dashboard.html           # Dashboard page
│   │   ├── prediction.html          # Prediction form
│   │   ├── bias_analysis.html       # Bias analysis page
│   │   ├── alerts.html              # Alerts page
│   │   ├── history.html             # Prediction history
│   │   └── reports.html             # Reports page
│   │
│   └── static/                      # Static files (CSS, JavaScript)
│       ├── css/
│       │   └── style.css            # Custom styles
│       └── js/
│           └── main.js              # Frontend JavaScript
│
├── ml_models/
│   ├── __init__.py
│   ├── train_model.py               # ML model training script
│   ├── predictor.py                 # Model loading and prediction
│   └── model.pkl                    # Trained model (generated)
│
├── config.py                        # Configuration management
├── run.py                           # Initialization and setup script
├── requirements.txt                 # Python dependencies
├── README.md                        # User guide
├── SETUP.md                         # Setup instructions
├── DEPLOYMENT.md                    # Deployment guide
└── PROJECT_DOCUMENTATION_REPORT.md  # This file
```

### Module Descriptions

#### Database Module (`app/database/`)
- **Connection Management**: SQLAlchemy engine and session factory
- **Models Definition**: User, Prediction, Alert models
- **Initialization**: Database table creation on startup

#### Routes Module (`app/routes/`)
- **auth.py**: JWT token generation, user registration, login/logout
- **prediction.py**: Prediction endpoint with bias and drift checks
- **dashboard.py**: Aggregated metrics and visualization data
- **alerts.py**: Alert CRUD operations and filtering
- **reports.py**: Report generation in multiple formats

#### Utils Module (`app/utils/`)
- **auth.py**: Password hashing with bcrypt, JWT token creation/verification
- **bias_check.py**: Fairness metric calculation, group analysis
- **drift_check.py**: Statistical drift detection
- **explainability.py**: Feature importance extraction
- **alerts.py**: Alert creation, severity determination

#### ML Models Module (`ml_models/`)
- **train_model.py**: Scikit-learn model training (Logistic Regression)
- **predictor.py**: Model loading and inference
- **model.pkl**: Serialized trained model

---

## Database Schema

### Entity-Relationship Diagram

```
┌─────────────┐         ┌──────────────┐         ┌──────────┐
│    User     │         │  Prediction  │         │  Alert   │
├─────────────┤         ├──────────────┤         ├──────────┤
│ id (PK)     │         │ id (PK)      │         │ id (PK)  │
│ username    │         │ input_data   │         │ type     │
│ password    │         │ prediction   │         │ severity │
│ role        │         │ confidence   │         │ message  │
└─────────────┘         │ actual       │         │ resolved │
                        │ user_id (FK) │         │ timestamp│
                        │ group        │         └──────────┘
                        │ model_version├─────────────┐
                        │ timestamp    │             │
                        └──────────────┘             │
                                                    └─────────┘
```

### User Table

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | Integer | PRIMARY KEY | Unique user identifier |
| username | String | UNIQUE, INDEX | User login name |
| hashed_password | String | NOT NULL | Bcrypt hashed password |
| role | String | DEFAULT 'user' | User role (admin, user) |

**Indexes:**
- username (unique)

### Prediction Table

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | Integer | PRIMARY KEY | Unique prediction identifier |
| input_data | Text | NOT NULL | JSON serialized input features |
| prediction | Float | NOT NULL | Model prediction value (0-1) |
| confidence | Float | NOT NULL | Confidence score |
| actual | Float | NULLABLE | Actual outcome (filled later) |
| user_id | Integer | NOT NULL | User who made prediction (FK) |
| group | String | NOT NULL | Demographic group |
| model_version | String | NOT NULL | Model version used |
| timestamp | DateTime | DEFAULT NOW() | Prediction timestamp |

**Indexes:**
- user_id (for filtering by user)
- timestamp (for time-series queries)
- group (for group analysis)

### Alert Table

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | Integer | PRIMARY KEY | Unique alert identifier |
| type | String | NOT NULL | Alert type (bias, drift, accuracy, compliance) |
| severity | String | NOT NULL | Severity level (HIGH, MEDIUM, LOW) |
| message | Text | NOT NULL | Alert message |
| resolved | Boolean | DEFAULT FALSE | Resolution status |
| timestamp | DateTime | DEFAULT NOW() | Alert creation timestamp |

**Indexes:**
- timestamp (for sorting)
- resolved (for filtering active alerts)

---

## API Documentation

### Base URL
```
http://localhost:8000
```

### API Documentation UIs
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Authentication

#### Get Token
```http
POST /token
Content-Type: application/x-www-form-urlencoded

username=admin&password=admin123
```

**Response:**
```json
{
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "token_type": "bearer"
}
```

**Headers for Authenticated Requests:**
```
Authorization: Bearer <access_token>
```

#### Register User
```http
POST /register
Content-Type: application/json

{
    "username": "newuser",
    "password": "securepassword"
}
```

#### Get Current User
```http
GET /users/me
Authorization: Bearer <token>
```

### Prediction Endpoints

#### Make Prediction
```http
POST /api/predict
Content-Type: application/json
Authorization: Bearer <token>

{
    "feature1": 0.5,
    "feature2": 1.2,
    "feature3": -0.8,
    "feature4": 0.3,
    "feature5": 0.9,
    "group": "Group A"
}
```

**Response:**
```json
{
    "prediction_id": 1,
    "prediction": 0.7234,
    "confidence": 0.92,
    "explanation": {
        "feature_importance": {
            "feature1": 0.25,
            "feature2": 0.35,
            "feature3": 0.15,
            "feature4": 0.10,
            "feature5": 0.15
        },
        "decision_path": ["Model evaluated all features"]
    },
    "bias_score": 0.08,
    "drift_score": 0.05,
    "alerts": []
}
```

#### Get Prediction History
```http
GET /api/predictions?skip=0&limit=10
Authorization: Bearer <token>
```

**Query Parameters:**
- `skip`: Number of records to skip (default: 0)
- `limit`: Number of records to return (default: 10)
- `group`: Filter by demographic group (optional)

#### Get Specific Prediction
```http
GET /api/predictions/{prediction_id}
Authorization: Bearer <token>
```

#### Update Actual Result
```http
PUT /api/predictions/{prediction_id}/actual
Content-Type: application/json
Authorization: Bearer <token>

{
    "actual": 1.0
}
```

### Dashboard Endpoints

#### Get Dashboard Data
```http
GET /api/dashboard-data
Authorization: Bearer <token>
```

**Response:**
```json
{
    "total_predictions": 1250,
    "active_alerts": 3,
    "system_accuracy": 0.89,
    "bias_score": 0.08,
    "drift_score": 0.05,
    "system_health": "good",
    "recent_alerts": [...],
    "prediction_trends": [...],
    "group_stats": [...]
}
```

#### Dashboard Page
```http
GET /dashboard
```
Returns HTML dashboard interface.

### Alert Endpoints

#### Get All Alerts
```http
GET /api/alerts?severity=HIGH&resolved=false
Authorization: Bearer <token>
```

**Query Parameters:**
- `severity`: Filter by severity (HIGH, MEDIUM, LOW)
- `resolved`: Filter by resolution status (true/false)
- `type`: Filter by alert type

#### Get Alert Statistics
```http
GET /api/alerts/stats
Authorization: Bearer <token>
```

**Response:**
```json
{
    "total_alerts": 45,
    "active_alerts": 12,
    "by_severity": {
        "HIGH": 3,
        "MEDIUM": 7,
        "LOW": 2
    },
    "by_type": {
        "bias": 5,
        "drift": 4,
        "accuracy": 2,
        "compliance": 1
    }
}
```

#### Resolve Alert
```http
POST /api/alerts/{alert_id}/resolve
Authorization: Bearer <token>
```

#### Alerts Page
```http
GET /alerts
```
Returns HTML alerts management interface.

### Report Endpoints

#### Audit Report
```http
GET /api/reports/audit
Authorization: Bearer <token>
```

**Response:**
```json
{
    "report_type": "audit",
    "generated_at": "2026-04-29T10:30:00Z",
    "start_date": "2026-04-01",
    "end_date": "2026-04-29",
    "summary": {...},
    "prediction_count": 1250,
    "alerts_count": 45,
    "audit_logs": [...]
}
```

#### Compliance Report
```http
GET /api/reports/compliance
Authorization: Bearer <token>
```

#### Summary Report
```http
GET /api/reports/summary
Authorization: Bearer <token>
```

#### Prediction Report
```http
GET /api/reports/predictions?start_date=2026-04-01&end_date=2026-04-29
Authorization: Bearer <token>
```

### Health & Status Endpoints

#### API Status
```http
GET /api/status
```

**Response:**
```json
{
    "status": "healthy",
    "service": "AI Governance System",
    "version": "1.0.0",
    "environment": "development"
}
```

---

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip or conda
- Git (optional, for cloning)
- PostgreSQL (optional, for production)

### Step 1: Clone the Repository

```bash
git clone https://github.com/sankeerthanakommu/Ai_governance.git
cd Ai_governance
```

### Step 2: Create Virtual Environment

```bash
# Using venv
python -m venv venv

# Activate (Linux/Mac)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Required Packages:**
- fastapi (web framework)
- uvicorn (ASGI server)
- sqlalchemy (ORM)
- scikit-learn (ML)
- pandas, numpy (data processing)
- shap (explainability)
- fairlearn (fairness)
- python-jose (JWT)
- passlib (password hashing)
- jinja2 (templates)

### Step 4: Configure Environment

Create `.env` file in project root:

```env
# Database
DATABASE_URL=sqlite:///./ai_governance.db

# JWT
SECRET_KEY=your-secret-key-change-in-production
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Environment
DEBUG=True
ENVIRONMENT=development
LOG_LEVEL=INFO

# API
API_HOST=0.0.0.0
API_PORT=8000
```

### Step 5: Initialize Database

```bash
python run.py --init-db
```

This command:
- Creates SQLite database file
- Creates all tables (users, predictions, alerts)
- Sets up indexes

### Step 6: Create Default Users

```bash
python run.py --create-user
```

This creates:
- Admin user: `admin` / `admin123`
- Test user: `test` / `test123`

### Step 7: Train ML Model

```bash
python ml_models/train_model.py
```

This:
- Loads training data
- Trains logistic regression model
- Saves model to `ml_models/model.pkl`

### Step 8: Start the Server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Output:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

### Step 9: Access the Application

Open browser and navigate to:
- **Application**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

**Login Credentials:**
- Username: `admin`
- Password: `admin123`

### Verification Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment activated
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Database initialized (`python run.py --init-db`)
- [ ] Default users created (`python run.py --create-user`)
- [ ] ML model trained (`python ml_models/train_model.py`)
- [ ] Server running on port 8000
- [ ] Can login with admin/admin123
- [ ] Dashboard loads and shows metrics
- [ ] Can make test predictions

---

## Configuration Guide

### Environment Variables

#### Database Configuration
```env
# SQLite (Development)
DATABASE_URL=sqlite:///./ai_governance.db

# PostgreSQL (Production)
DATABASE_URL=postgresql://username:password@localhost:5432/ai_governance
```

#### JWT Configuration
```env
SECRET_KEY=your-secret-key-minimum-32-characters
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

**Important:** Change `SECRET_KEY` in production!

#### Application Configuration
```env
DEBUG=True                          # Debug mode
ENVIRONMENT=development             # development, production, testing
API_HOST=0.0.0.0                   # Server host
API_PORT=8000                       # Server port
LOG_LEVEL=INFO                      # Logging level
```

### Monitoring Thresholds

Edit in `config.py`:

```python
# Bias threshold (fairness)
BIAS_THRESHOLD = 0.15  # 15%

# Drift threshold (model behavior change)
DRIFT_THRESHOLD = 0.15  # 15%

# Alert severity thresholds
ACCURACY_THRESHOLD = 0.80  # 80% accuracy
```

### Database Configurations

#### SQLite (Development)
```python
DATABASE_URL=sqlite:///./ai_governance.db
```
- File-based database
- No server required
- Good for development and testing
- Not suitable for production

#### PostgreSQL (Production)
```python
DATABASE_URL=postgresql://user:password@host:5432/database_name
```

**Installation:**
```bash
# Ubuntu/Debian
sudo apt-get install postgresql postgresql-contrib

# Create database
createdb ai_governance

# Create user
createuser -P ai_governance_user
```

**Connection String:**
```python
DATABASE_URL=postgresql://ai_governance_user:password@localhost:5432/ai_governance
```

### CORS Configuration

Edit in `app/main.py`:

```python
# Development (allow all)
allow_origins=["*"]

# Production (specific domains)
allow_origins=[
    "https://yourdomain.com",
    "https://app.yourdomain.com"
]
```

---

## Development Guide

### Project Structure for Development

```
Working on a New Feature:
1. Create a branch: git checkout -b feature/new-feature
2. Make changes in appropriate modules
3. Write/update tests
4. Test locally: pytest
5. Commit: git commit -m "Add new feature"
6. Push: git push origin feature/new-feature
7. Create pull request
```

### Adding a New API Endpoint

**1. Define the route in `app/routes/new_feature.py`:**

```python
from fastapi import APIRouter, Depends
from app.database import SessionLocal
from sqlalchemy.orm import Session

router = APIRouter(prefix="/api", tags=["new-feature"])

@router.get("/new-endpoint")
async def new_endpoint(db: Session = Depends(get_db)):
    """Description of the endpoint"""
    # Implementation here
    return {"status": "success"}
```

**2. Register the router in `app/main.py`:**

```python
from app.routes import new_feature
app.include_router(new_feature.router)
```

**3. Test the endpoint:**

```bash
curl http://localhost:8000/api/new-endpoint
```

### Adding a New Utility Function

Create function in appropriate `app/utils/` module:

```python
def new_utility_function(data: dict) -> dict:
    """
    Description of what this function does.
    
    Args:
        data: Input data description
        
    Returns:
        Output description
    """
    # Implementation
    return result
```

### Creating Database Migrations

Using Alembic for schema changes:

```bash
# Initialize Alembic (one-time)
alembic init migrations

# Create migration
alembic revision --autogenerate -m "Add new column"

# Apply migration
alembic upgrade head
```

### Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_auth.py

# Run with coverage
pytest --cov=app

# Run with verbose output
pytest -v
```

### Code Standards

```bash
# Format code with Black
black app/

# Check style with Flake8
flake8 app/

# Check type hints with mypy
mypy app/
```

### Debugging

**Local Debugging:**
```python
# In your code
import logging
logger = logging.getLogger(__name__)
logger.debug(f"Debug message: {variable}")
```

**Interactive Debugging:**
```python
# Start debugger
breakpoint()

# Or use pdb
import pdb; pdb.set_trace()
```

**View Logs:**
```bash
# Follow logs in real-time
tail -f logs/app.log
```

---

## Deployment

### Pre-Deployment Checklist

- [ ] Environment variables configured
- [ ] Database migrated
- [ ] Tests passing
- [ ] SECRET_KEY changed
- [ ] DEBUG=False
- [ ] ENVIRONMENT=production
- [ ] CORS configured for production domain
- [ ] HTTPS enabled
- [ ] Database backups
- [ ] Monitoring set up

### Deployment Steps

#### 1. Using systemd (Linux)

Create `/etc/systemd/system/ai-governance.service`:

```ini
[Unit]
Description=AI Governance System
After=network.target

[Service]
Type=notify
User=www-data
WorkingDirectory=/var/www/ai-governance
ExecStart=/var/www/ai-governance/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
Restart=on-failure
RestartSec=5s

[Install]
WantedBy=multi-user.target
```

**Start service:**
```bash
sudo systemctl start ai-governance
sudo systemctl enable ai-governance
sudo systemctl status ai-governance
```

#### 2. Using Docker

Create `Dockerfile`:

```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build and run:
```bash
docker build -t ai-governance .
docker run -p 8000:8000 -e DATABASE_URL=postgresql://... ai-governance
```

#### 3. Using Nginx Reverse Proxy

Configure `/etc/nginx/sites-available/ai-governance`:

```nginx
server {
    listen 80;
    server_name yourdomain.com;
    
    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Enable and test:
```bash
sudo ln -s /etc/nginx/sites-available/ai-governance /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

#### 4. SSL/TLS with Let's Encrypt

```bash
sudo apt-get install certbot python3-certbot-nginx
sudo certbot --nginx -d yourdomain.com
```

### Backup & Recovery

#### Database Backup

**PostgreSQL:**
```bash
pg_dump ai_governance > backup.sql
gzip backup.sql
```

**Restore:**
```bash
gunzip backup.sql.gz
psql ai_governance < backup.sql
```

#### Application Files
```bash
tar -czf ai-governance-backup.tar.gz /var/www/ai-governance/
```

### Monitoring in Production

#### Health Check
```bash
curl https://yourdomain.com/api/status
```

#### Logs
```bash
# View application logs
journalctl -u ai-governance -f

# View Nginx logs
tail -f /var/log/nginx/error.log
```

#### Metrics
- CPU usage
- Memory usage
- Database connection pool
- Active requests
- Response time

---

## Monitoring & Maintenance

### Key Metrics to Monitor

**Application Metrics:**
- Request latency (p50, p95, p99)
- Error rate (4xx, 5xx)
- Active connections
- CPU and memory usage

**Business Metrics:**
- Total predictions
- Active alerts
- System accuracy
- Bias score
- Drift score

**Database Metrics:**
- Connection pool usage
- Query execution time
- Database size growth
- Index efficiency

### Regular Maintenance Tasks

#### Daily
- Review active alerts in dashboard
- Check system health status
- Monitor error rates

#### Weekly
- Review system performance
- Check database growth
- Analyze bias metrics
- Review prediction accuracy

#### Monthly
- Full system audit report
- Database optimization
- Security audit
- Performance analysis
- Dependency updates check

#### Quarterly
- Model retraining assessment
- Capacity planning
- Security audit
- Disaster recovery drill

### Database Maintenance

#### Check Database Health
```sql
-- PostgreSQL
SELECT datname, pg_size_pretty(pg_database_size(datname)) as size
FROM pg_database;
```

#### Optimize Queries
```sql
-- Analyze query performance
EXPLAIN ANALYZE SELECT * FROM predictions WHERE group='Group A';

-- Reindex
REINDEX TABLE predictions;
```

#### Backup Verification
```bash
# Test backup restore in staging environment
```

### Performance Optimization

#### Database Optimization
- Add indexes on frequently queried columns
- Archive old predictions
- Optimize query performance

#### Application Optimization
- Enable caching
- Optimize API response times
- Monitor memory usage

#### Model Optimization
- Retrain with recent data
- Consider ensemble methods
- Monitor prediction latency

---

## Security Considerations

### Authentication & Authorization

1. **Change Default Credentials**
   - Change admin password immediately
   - Use strong passwords (min 12 characters)

2. **JWT Token Security**
   - Change SECRET_KEY in production
   - Use short expiration times (30 minutes)
   - Implement token rotation

3. **Role-Based Access Control**
   - Assign appropriate roles (admin, user)
   - Limit admin access
   - Regular role audits

### Network Security

1. **HTTPS/TLS**
   - Enable HTTPS in production
   - Use valid SSL certificates
   - Enforce HTTPS redirect

2. **CORS Configuration**
   - Restrict to known domains
   - Don't use `allow_origins=["*"]` in production

3. **API Rate Limiting**
   - Implement rate limiting per user
   - Prevent brute force attacks
   - Set reasonable request limits

### Data Security

1. **Database Security**
   - Use strong database passwords
   - Encrypt sensitive data
   - Regular backups with encryption

2. **Data Privacy**
   - Comply with GDPR, CCPA
   - Implement data retention policies
   - Secure personal data

3. **Audit Logging**
   - Log all access
   - Monitor suspicious activity
   - Maintain audit trails

### Security Best Practices

1. **Regular Updates**
   - Keep dependencies updated
   - Monitor security advisories
   - Apply patches promptly

2. **Monitoring**
   - Monitor for unauthorized access
   - Track API usage
   - Alert on suspicious activity

3. **Incident Response**
   - Have incident response plan
   - Document security incidents
   - Regular security reviews

### Production Checklist

- [ ] DEBUG=False
- [ ] SECRET_KEY changed (>32 characters)
- [ ] HTTPS enabled
- [ ] CORS configured properly
- [ ] Database password strong
- [ ] Rate limiting enabled
- [ ] Input validation implemented
- [ ] SQL injection prevention (use ORM)
- [ ] XSS prevention (template escaping)
- [ ] CSRF tokens if applicable
- [ ] Security headers set (CSP, X-Frame-Options, etc.)
- [ ] Regular backups encrypted
- [ ] Monitoring and logging enabled

---

## Troubleshooting

### Common Issues and Solutions

#### 1. Database Connection Error

**Error:** `sqlite3.OperationalError: unable to open database file`

**Solution:**
```bash
# Check database file exists
ls -la ai_governance.db

# Reinitialize database
python run.py --init-db

# Check DATABASE_URL in .env
cat .env
```

#### 2. Port Already in Use

**Error:** `Address already in use`

**Solution:**
```bash
# Find process using port 8000
lsof -i :8000

# Kill process if needed
kill -9 <PID>

# Or use different port
uvicorn app.main:app --port 8001
```

#### 3. Module Not Found Error

**Error:** `ModuleNotFoundError: No module named 'fastapi'`

**Solution:**
```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt

# Check Python version
python --version
```

#### 4. JWT Token Expired

**Error:** `Could not validate credentials`

**Solution:**
```bash
# Logout and login again to get new token
# Or increase ACCESS_TOKEN_EXPIRE_MINUTES in .env
```

#### 5. Model Not Found

**Error:** `FileNotFoundError: ml_models/model.pkl`

**Solution:**
```bash
# Train model first
python ml_models/train_model.py

# Verify model exists
ls -la ml_models/model.pkl
```

#### 6. Template Not Found

**Error:** `TemplateNotFound: base.html`

**Solution:**
```bash
# Verify templates exist
ls -R app/templates/

# Check Jinja2 configuration in app/main.py
```

#### 7. CORS Error

**Error:** `Access to XMLHttpRequest blocked by CORS policy`

**Solution:**
```bash
# Update CORS configuration in app/main.py
allow_origins=["http://localhost:3000", "https://yourdomain.com"]

# Restart server
```

#### 8. Database Locked

**Error:** `database is locked`

**Solution:**
```bash
# SQLite issue - check for multiple connections
# Migrate to PostgreSQL for production

# Or use SQLite with proper connection pooling
```

### Debug Mode

Enable debug logging:

```python
# In config.py
LOG_LEVEL = "DEBUG"

# In .env
DEBUG=True
LOG_LEVEL=DEBUG
```

View logs:
```bash
# Terminal output
tail -f logs/app.log

# Search for errors
grep "ERROR" logs/app.log
```

### Performance Issues

**Slow Predictions:**
```bash
# Check model file size
ls -lh ml_models/model.pkl

# Profile prediction endpoint
python -m cProfile -s cumulative app/main.py
```

**High Memory Usage:**
```bash
# Monitor memory
htop

# Check memory leaks
tracemalloc (Python built-in)
```

**Slow Database Queries:**
```bash
# Enable query logging
SQLALCHEMY_ECHO = True

# Analyze slow queries
EXPLAIN ANALYZE <query>
```

---

## Future Roadmap

### Version 1.1 (Q2 2026)
- [ ] Multi-model support
- [ ] Advanced SHAP explainability
- [ ] Real-time API streaming
- [ ] Mobile app interface
- [ ] GraphQL API endpoint

### Version 1.2 (Q3 2026)
- [ ] Fairness constraints enforcement
- [ ] Model A/B testing framework
- [ ] Auto-scaling capabilities
- [ ] Advanced drift detection algorithms
- [ ] Integration with model registries

### Version 1.3 (Q4 2026)
- [ ] Federated learning support
- [ ] Blockchain audit trail
- [ ] Advanced analytics dashboard
- [ ] Predictive alerting
- [ ] Custom fairness metrics

### Long-term Vision
- Multi-tenant architecture
- Enterprise feature set
- Industry-specific implementations
- Automated model governance
- Compliance automation

---

## Appendix

### A. Quick Command Reference

```bash
# Setup
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Initialize
python run.py --init-db
python run.py --create-user

# Training
python ml_models/train_model.py

# Running
uvicorn app.main:app --reload

# Testing
pytest -v

# Code quality
black app/
flake8 app/
```

### B. API Quick Reference

```bash
# Login
curl -X POST http://localhost:8000/token \
  -d "username=admin&password=admin123"

# Make prediction
curl -X POST http://localhost:8000/api/predict \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token>" \
  -d '{...}'

# Get dashboard data
curl http://localhost:8000/api/dashboard-data \
  -H "Authorization: Bearer <token>"

# Get alerts
curl http://localhost:8000/api/alerts \
  -H "Authorization: Bearer <token>"
```

### C. File Locations

| File | Purpose |
|------|---------|
| `app/main.py` | FastAPI application entry point |
| `config.py` | Configuration management |
| `requirements.txt` | Python dependencies |
| `.env` | Environment variables |
| `ml_models/model.pkl` | Trained ML model |
| `ai_governance.db` | SQLite database |

### D. Support Resources

- **API Docs**: http://localhost:8000/docs
- **GitHub Issues**: https://github.com/sankeerthanakommu/Ai_governance/issues
- **Email**: sankeerthanam@example.com

---

## Document Information

- **Document Version**: 1.0.0
- **Last Updated**: 2026-04-29
- **Author**: AI Governance Documentation Team
- **Status**: Final
- **Classification**: Public

---

**End of Document**
