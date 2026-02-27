from sqlalchemy import Column, Integer, Float, String, DateTime
from datetime import datetime
from database import Base

class PatientVital(Base):
    __tablename__ = "patient_vitals"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(String, index=True)
    heart_rate = Column(Integer)
    spo2 = Column(Integer)
    temperature = Column(Float)
    pain_score = Column(Integer)
    recovery_score = Column(Float)
    risk_level = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)