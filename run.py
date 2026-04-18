#!/usr/bin/env python
"""
AI Governance and Compliance Monitoring System - Startup Script
"""

import os
import sys
import argparse
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def create_default_user(db_url="sqlite:///./ai_governance.db"):
    """Create a default admin user for testing"""
    from app.database import SessionLocal, engine, Base
    from app.database.models import User
    from app.utils.auth import get_password_hash
    
    # Create tables
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        # Check if admin user exists
        admin = db.query(User).filter(User.username == "admin").first()
        if not admin:
            # Create admin user
            hashed_password = get_password_hash("admin123")
            admin = User(
                username="admin",
                hashed_password=hashed_password,
                role="admin"
            )
            db.add(admin)
            db.commit()
            print("✅ Default admin user created (username: admin, password: admin123)")
        else:
            print("ℹ️  Admin user already exists")
            
        # Create test user
        test_user = db.query(User).filter(User.username == "test").first()
        if not test_user:
            hashed_password = get_password_hash("test123")
            test_user = User(
                username="test",
                hashed_password=hashed_password,
                role="user"
            )
            db.add(test_user)
            db.commit()
            print("✅ Default test user created (username: test, password: test123)")
        else:
            print("ℹ️  Test user already exists")
            
    finally:
        db.close()

def main():
    parser = argparse.ArgumentParser(description='AI Governance System')
    parser.add_argument('--init-db', action='store_true', help='Initialize database')
    parser.add_argument('--create-user', action='store_true', help='Create default users')
    parser.add_argument('--train-model', action='store_true', help='Train ML model')
    parser.add_argument('--run-server', action='store_true', help='Start the web server')
    args = parser.parse_args()
    
    if args.init_db:
        print("🔨 Initializing database...")
        from app.database import engine, Base
        Base.metadata.create_all(bind=engine)
        print("✅ Database initialized")
    
    if args.create_user:
        print("👤 Creating default users...")
        create_default_user()
    
    if args.train_model:
        print("🤖 Training ML model...")
        from ml_models.train_model import train_and_save_model
        train_and_save_model()
        print("✅ Model trained")
    
    if args.run_server:
        print("🚀 Starting web server...")
        import uvicorn
        uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
    
    if not any([args.init_db, args.create_user, args.train_model, args.run_server]):
        print("""
        AI Governance and Compliance Monitoring System
        
        Usage:
            python run.py --init-db          # Initialize database
            python run.py --create-user      # Create default users
            python run.py --train-model      # Train ML model
            python run.py --run-server       # Start the web server
            
        Alternative server start:
            uvicorn app.main:app --reload
        """)

if __name__ == '__main__':
    main()
