"""
Diabetes Risk Assessment & Scoring Module

Author: Mobeen Fatima
"""

import random
from typing import Dict, Any, Union
import numpy as np


def calculate_diabetes_risk_score(patient: Dict[str, Any]) -> int:
    """
    Calculates an integrated Diabetes Risk Score ranging from 0 to 100 
    based on biological markers, medical conditions, and lifestyle habits.
    """
    score = 0

    # Age Evaluation
    age = patient.get("Age", np.nan)
    if not np.isnan(age):
        if age >= 60:
            score += 12
        elif age >= 45:
            score += 7
        elif age >= 30:
            score += 3

    # Body Mass Index (BMI)
    bmi = patient.get("BMI", np.nan)
    if not np.isnan(bmi):
        if bmi >= 35:
            score += 10
        elif bmi >= 30:
            score += 7
        elif bmi >= 25:
            score += 3

    # Fasting Glycemic Control
    glucose = patient.get("Fasting_Blood_Sugar", patient.get("Blood_Glucose", np.nan))
    if not np.isnan(glucose):
        if glucose >= 126:
            score += 20
        elif glucose >= 100:
            score += 10

    # Glycated Hemoglobin (HbA1c)
    hba1c = patient.get("HbA1c", np.nan)
    if not np.isnan(hba1c):
        if hba1c >= 6.5:
            score += 18
        elif hba1c >= 5.7:
            score += 8

    # Blood Pressure Markers
    if patient.get("Blood_Pressure_Systolic", 0) >= 140:
        score += 6
    if patient.get("Blood_Pressure_Diastolic", 0) >= 90:
        score += 4

    # Lipid Profile (Cholesterol)
    chol = patient.get("Total_Cholesterol", np.nan)
    if not np.isnan(chol):
        if chol >= 240:
            score += 5
        elif chol >= 200:
            score += 3

    # Behavioral & Lifestyle Indicators
    if patient.get("Physical_Activity_Level") == "Low":
        score += 6
    if patient.get("Diet_Quality") == "Poor":
        score += 6
    if patient.get("Smoking_Status") == "Current":
        score += 5
    if patient.get("Alcohol_Consumption") == "Frequently":
        score += 4

    sleep = patient.get("Sleep_Hours", np.nan)
    if not np.isnan(sleep) and sleep < 6:
        score += 3

    if patient.get("Stress_Level") == "High":
        score += 5

    # Medical & Genetics History
    if patient.get("Family_History_Diabetes") == "Yes":
        score += 10
    if patient.get("Hypertension") == "Yes":
        score += 6
    if patient.get("Heart_Disease") == "Yes":
        score += 5
    if patient.get("Fatty_Liver") == "Yes":
        score += 4
    if patient.get("PCOS") == "Yes":
        score += 5

    # Medication Adherence
    if patient.get("Medication_Adherence") == "Poor":
        score += 4

    return max(0, min(score, 100))


def classify_diabetes_risk(score: Union[int, float]) -> str:
    """Classifies risk score into High, Moderate, or Low categories."""
    if score >= 65:
        return "High"
    elif score >= 35:
        return "Moderate"
    return "Low"


def evaluate_doctor_consultation(risk: str) -> str:
    """Determines doctor consultation necessity probabilistic weighting based on risk."""
    if risk == "High":
        return "Yes"
    elif risk == "Moderate":
        return random.choices(["Yes", "No"], weights=[75, 25])[0]
    return random.choices(["Yes", "No"], weights=[10, 90])[0]


def generate_ai_recommendation(risk: str) -> str:
    """Returns contextual lifestyle/medical recommendations based on risk score."""
    recommendations = {
        "High": [
            "Consult Endocrinologist Immediately",
            "Begin Diabetes Management Plan",
            "Strict Blood Sugar Monitoring",
            "Immediate Lifestyle Intervention",
            "Medical Evaluation Required",
        ],
        "Moderate": [
            "Increase Physical Activity",
            "Reduce Sugar Intake",
            "Monitor Blood Glucose",
            "Weight Management Program",
            "Healthy Diet Plan",
        ],
        "Low": [
            "Maintain Healthy Lifestyle",
            "Annual Diabetes Screening",
            "Balanced Diet",
            "Exercise Regularly",
            "Routine Health Checkup",
        ],
    }
    return random.choice(recommendations.get(risk, recommendations["Low"]))