from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, List
from datetime import datetime

app = FastAPI(title="AI Proactive Recovery Monitoring Agent")

# -------------------------------
# In-Memory Storage
# -------------------------------

patients: Dict[str, dict] = {}
patient_history: Dict[str, List[dict]] = {}
alerts: List[dict] = []


# -------------------------------
# Request Models
# -------------------------------

class RegisterRequest(BaseModel):
    patient_id: str
    name: str
    checkin_slots: List[str]


class ReplyRequest(BaseModel):
    patient_id: str
    heart_rate: int
    spo2: int
    temperature: float
    pain_score: int


# -------------------------------
# Core Analysis Engine
# -------------------------------

def analyze_patient(heart_rate, spo2, temperature, pain_score):
    risk_points = 0
    explanation = []

    if heart_rate > 110:
        risk_points += 2
        explanation.append("Elevated heart rate detected")

    if spo2 < 94:
        risk_points += 3
        explanation.append("Low oxygen saturation")

    if temperature > 100.4:
        risk_points += 2
        explanation.append("Fever detected")

    if pain_score >= 7:
        risk_points += 2
        explanation.append("High pain level reported")

    if risk_points >= 7:
        risk_level = "HIGH"
        recovery_score = 0
        next_follow_up_hours = 4
        doctor_alert = True
    elif risk_points >= 4:
        risk_level = "MEDIUM"
        recovery_score = 25
        next_follow_up_hours = 12
        doctor_alert = False
    else:
        risk_level = "LOW"
        recovery_score = 100
        next_follow_up_hours = 24
        doctor_alert = False
        if not explanation:
            explanation.append("Vitals within normal recovery range")

    return {
        "risk_level": risk_level,
        "recovery_score": recovery_score,
        "risk_points": risk_points,
        "explanation": explanation,
        "next_follow_up_hours": next_follow_up_hours,
        "doctor_alert": doctor_alert
    }


# -------------------------------
# 1️⃣ Register Patient
# -------------------------------

@app.post("/register")
def register_patient(request: RegisterRequest):
    if request.patient_id in patients:
        return {"message": "Patient already registered."}

    patients[request.patient_id] = {
        "name": request.name,
        "checkin_slots": request.checkin_slots
    }

    patient_history[request.patient_id] = []

    return {
        "message": "Patient registered successfully.",
        "patient": patients[request.patient_id]
    }


# -------------------------------
# 2️⃣ Trigger Proactive Check-in
# -------------------------------

@app.post("/trigger-checkin/{patient_id}")
def trigger_checkin(patient_id: str):
    if patient_id not in patients:
        return {"message": "Patient not found"}

    name = patients[patient_id]["name"]

    return {
        "message": f"Hello {name}, this is your scheduled health check-in. "
                   f"Please share your heart rate, SpO2, temperature, and pain score."
    }


# -------------------------------
# 3️⃣ Patient Reply (Autonomous Processing)
# -------------------------------

@app.post("/reply")
def patient_reply(request: ReplyRequest):
    if request.patient_id not in patients:
        return {"message": "Patient not registered"}

    # Analyze vitals
    result = analyze_patient(
        request.heart_rate,
        request.spo2,
        request.temperature,
        request.pain_score
    )

    # Store record
    record = {
        "timestamp": datetime.now().isoformat(),
        "heart_rate": request.heart_rate,
        "spo2": request.spo2,
        "temperature": request.temperature,
        "pain_score": request.pain_score,
        "risk_level": result["risk_level"],
        "recovery_score": result["recovery_score"]
    }

    patient_history[request.patient_id].append(record)

    # Trend Detection (last 3 scores worsening)
    trend_alert = None
    history = patient_history[request.patient_id]

    if len(history) >= 3:
        last_three = history[-3:]
        scores = [r["recovery_score"] for r in last_three]

        if scores[0] > scores[1] > scores[2]:
            trend_alert = "Recovery trend worsening significantly"
            result["doctor_alert"] = True
            result["next_follow_up_hours"] = 4

    # Store alert if needed
    if result["doctor_alert"]:
        alerts.append({
            "patient_id": request.patient_id,
            "timestamp": datetime.now().isoformat(),
            "reason": "High risk or worsening trend detected"
        })

    return {
        "analysis": result,
        "trend_alert": trend_alert
    }


# -------------------------------
# 4️⃣ View Patient History
# -------------------------------

@app.get("/history/{patient_id}")
def get_patient_history(patient_id: str):
    if patient_id not in patient_history:
        return {"message": "No history found for this patient"}

    return {
        "patient_id": patient_id,
        "total_records": len(patient_history[patient_id]),
        "history": patient_history[patient_id]
    }


# -------------------------------
# 5️⃣ View Alerts (Doctor Dashboard Simulation)
# -------------------------------

@app.get("/alerts")
def get_alerts():
    return {
        "total_alerts": len(alerts),
        "alerts": alerts
    }