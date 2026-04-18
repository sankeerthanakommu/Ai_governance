from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Text
from sqlalchemy.sql import func
from app.database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    role = Column(String, default="user")

class Prediction(Base):
    __tablename__ = "predictions"
    id = Column(Integer, primary_key=True, index=True)
    input_data = Column(Text)
    prediction = Column(Float)
    confidence = Column(Float)
    actual = Column(Float, nullable=True)
    user_id = Column(Integer)
    group = Column(String)
    model_version = Column(String)
    timestamp = Column(DateTime, default=func.now())

class Alert(Base):
    __tablename__ = "alerts"
    id = Column(Integer, primary_key=True, index=True)
    type = Column(String)  # bias, drift, etc.
    severity = Column(String)
    message = Column(Text)
    resolved = Column(Boolean, default=False)
    timestamp = Column(DateTime, default=func.now())