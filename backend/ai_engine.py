def analyze_patient(heart_rate, spo2, temperature, pain_score):
    risk_points = 0
    explanation = []

    # Heart Rate Check
    if heart_rate < 50:
        risk_points += 2
        explanation.append("Heart rate critically low")

    elif heart_rate > 110:
        risk_points += 2
        explanation.append("Elevated heart rate detected")

    # Oxygen Level Check
    if spo2 < 94:
        risk_points += 3
        explanation.append("Low oxygen saturation")

    # Temperature Check
    if temperature > 100.4:
        risk_points += 2
        explanation.append("Fever detected")

    # Pain Score Check
    if pain_score > 7:
        risk_points += 2
        explanation.append("High pain level reported")

    # Calculate Recovery Score (0–100)
    recovery_score = max(0, 100 - (risk_points * 15))

    # Risk Level Classification
    if risk_points >= 6:
        risk_level = "HIGH"
    elif risk_points >= 3:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    # If no issues found
    if len(explanation) == 0:
        explanation.append("Vitals within normal recovery range")

    return {
        "recovery_score": recovery_score,
        "risk_level": risk_level,
        "risk_points": risk_points,
        "explanation": explanation
    }