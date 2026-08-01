"""
Diabetes Risk Dataset - Sample Generator

Author: Mobeen Fatima
Description: Demonstrates how to generate sample synthetic patient records,
             apply risk score calculations, and export clean/noisy datasets.
"""

import os
import sys
import random
import numpy as np
import pandas as pd

# Add src folder to module path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.risk_calculator import (
    calculate_diabetes_risk_score,
    classify_diabetes_risk,
    generate_ai_recommendation,
    evaluate_doctor_consultation
)
from src.missing_values import add_missing_values, inject_missing_value

NUM_SAMPLES = 100
SEED = 42

random.seed(SEED)
np.random.seed(SEED)

COUNTRIES = [
    "United States", "Canada", "United Kingdom", "Germany", "France",
    "Italy", "Spain", "Australia", "Japan", "South Korea", "China", "India",
    "Pakistan", "Brazil", "Mexico", "Turkey", "South Africa", "Saudi Arabia"
]

WORK_TYPES = ["Private", "Government", "Business", "Student", "Retired"]


def generate_patient_record(patient_id: int) -> dict:
    """Generates a single synthetic patient profile with calculated metrics."""
    age = random.randint(18, 85)
    gender = random.choice(["Male", "Female", "Other"])
    
    height = round(random.uniform(145.0, 195.0), 1)
    weight = round(random.uniform(45.0, 125.0), 1)
    bmi = round(weight / ((height / 100) ** 2), 1)
    
    waist = round(random.uniform(60.0, 135.0), 1)
    glucose = round(random.uniform(70.0, 240.0), 1)
    hba1c = round(random.uniform(4.5, 11.5), 1)
    fasting = round(random.uniform(65.0, 210.0), 1)
    insulin = round(random.uniform(2.0, 40.0), 1)
    
    systolic = random.randint(95, 185)
    diastolic = random.randint(60, 115)
    cholesterol = round(random.uniform(130.0, 310.0), 1)
    hdl = round(random.uniform(25.0, 85.0), 1)
    ldl = round(random.uniform(50.0, 210.0), 1)
    triglycerides = round(random.uniform(60.0, 380.0), 1)
    heart_rate = random.randint(55, 115)
    
    activity = random.choice(["Low", "Moderate", "High"])
    exercise = round(random.uniform(0.0, 10.0), 1)
    walking = round(random.uniform(0.0, 180.0), 1)
    diet = random.choice(["Healthy", "Average", "Poor"])
    sugar = random.choice(["Low", "Moderate", "High"])
    sleep = round(random.uniform(4.0, 9.5), 1)
    stress = random.choice(["Low", "Moderate", "High"])
    smoking = random.choice(["Never", "Former", "Current"])
    alcohol = random.choice(["Never", "Occasionally", "Frequently"])
    
    family_diabetes = random.choice(["Yes", "No"])
    hypertension = random.choice(["Yes", "No"])
    heart_disease = random.choice(["Yes", "No"])
    fatty_liver = random.choice(["Yes", "No"])
    
    # Biological accuracy fix: PCOS restricted to females
    pcos = random.choice(["Yes", "No"]) if gender == "Female" else "No"
    
    medication = random.choice(["Good", "Average", "Poor"])
    residence = random.choice(["Urban", "Rural"])
    water = round(random.uniform(1.0, 4.5), 1)

    # Dictionary used for risk scoring logic
    patient_data = {
        "Age": age,
        "BMI": bmi,
        "Blood_Glucose": glucose,
        "HbA1c": hba1c,
        "Fasting_Blood_Sugar": fasting,
        "Insulin_Level": insulin,
        "Blood_Pressure_Systolic": systolic,
        "Blood_Pressure_Diastolic": diastolic,
        "Total_Cholesterol": cholesterol,
        "Smoking_Status": smoking,
        "Alcohol_Consumption": alcohol,
        "Physical_Activity_Level": activity,
        "Sleep_Hours": sleep,
        "Stress_Level": stress,
        "Diet_Quality": diet,
        "Sugar_Intake_Level": sugar,
        "Exercise_Hours_Per_Week": exercise,
        "Daily_Walking_Minutes": walking,
        "Family_History_Diabetes": family_diabetes,
        "Hypertension": hypertension,
        "Heart_Disease": heart_disease,
        "Fatty_Liver": fatty_liver,
        "PCOS": pcos,
        "Medication_Adherence": medication,
        "Residence_Type": residence
    }

    # Calculate Logic Outputs
    risk_score = calculate_diabetes_risk_score(patient_data)
    risk_tier = classify_diabetes_risk(risk_score)
    recommendation = generate_ai_recommendation(risk_tier)
    doctor_needed = evaluate_doctor_consultation(risk_tier)

    # Full record structure with optional field missingness
    return {
        "Patient_ID": patient_id,
        "Age": inject_missing_value(age, 0.01),
        "Gender": gender,
        "Country": random.choice(COUNTRIES),
        "Height_cm": inject_missing_value(height, 0.02),
        "Weight_kg": inject_missing_value(weight, 0.02),
        "BMI": bmi,
        "Waist_Circumference_cm": waist,
        "Blood_Glucose": inject_missing_value(glucose, 0.02),
        "HbA1c": inject_missing_value(hba1c, 0.02),
        "Fasting_Blood_Sugar": fasting,
        "Insulin_Level": insulin,
        "Blood_Pressure_Systolic": systolic,
        "Blood_Pressure_Diastolic": diastolic,
        "Total_Cholesterol": cholesterol,
        "HDL": hdl,
        "LDL": ldl,
        "Triglycerides": triglycerides,
        "Heart_Rate": heart_rate,
        "Physical_Activity_Level": activity,
        "Exercise_Hours_Per_Week": inject_missing_value(exercise, 0.02),
        "Daily_Walking_Minutes": inject_missing_value(walking, 0.02),
        "Diet_Quality": diet,
        "Sugar_Intake_Level": sugar,
        "Sleep_Hours": inject_missing_value(sleep, 0.02),
        "Stress_Level": stress,
        "Smoking_Status": smoking,
        "Alcohol_Consumption": alcohol,
        "Family_History_Diabetes": family_diabetes,
        "Hypertension": hypertension,
        "Heart_Disease": heart_disease,
        "Fatty_Liver": fatty_liver,
        "PCOS": pcos,
        "Medication_Adherence": medication,
        "Work_Type": random.choice(WORK_TYPES),
        "Residence_Type": residence,
        "Daily_Water_Intake_L": water,
        "Diabetes_Risk_Score": risk_score,
        "Diabetes_Risk": risk_tier,
        "AI_Health_Recommendation": recommendation,
        "Doctor_Consultation_Needed": doctor_needed
    }


def main():
    print(f"Generating {NUM_SAMPLES} sample patient records...")
    records = [generate_patient_record(pid) for pid in range(1, NUM_SAMPLES + 1)]
    
    df = pd.DataFrame(records)
    
    # Inject missing values across lab indicators
    df = add_missing_values(df, missing_rate=0.03)
    
    print("\nSample Dataset Head:")
    print(df[["Patient_ID", "Age", "BMI", "Fasting_Blood_Sugar", "Diabetes_Risk_Score", "Diabetes_Risk"]].head())
    
    print("\nRisk Category Distribution (%):")
    print((df["Diabetes_Risk"].value_counts(normalize=True) * 100).round(2))
    
    output_path = "diabetes_risk_sample.csv"
    df.to_csv(output_path, index=False)
    print(f"\nSample dataset successfully generated and saved to '{output_path}'!")


if __name__ == "__main__":
    main()