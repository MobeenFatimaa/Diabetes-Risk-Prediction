# Diabetes Risk Prediction

A Python-based synthetic diabetes dataset generation framework designed to create realistic healthcare datasets for machine learning, data analysis, education, and research.

This repository contains the complete logic used to generate, clean, and validate a synthetic diabetes risk prediction dataset. The generated data can be used to develop and evaluate machine learning models without exposing real patient information.

---

## Overview

This project provides a modular pipeline for generating realistic synthetic diabetes patient records. It includes utilities for calculating diabetes risk scores, simulating missing values, and producing datasets suitable for machine learning and data science workflows.

---

## Features

- Synthetic diabetes patient data generation
- Diabetes risk score calculation
- Missing value simulation
- Modular and reusable Python code
- Configurable dataset generation pipeline
- Reproducible synthetic data generation
- Suitable for research, education, and ML projects

---

## Project Structure

```
diabetes/
│
├── examples/
│   └── Example scripts
│
├── src/
│   ├── missing_values.py
│   └── risk_calculator.py
│
├── generate_sample.py
├── requirements.txt
└── .gitignore
```

---

## Usage

Generate a sample dataset:

```bash
python generate_sample.py
```

The script will generate a synthetic diabetes dataset using the implemented generation pipeline.

---

## Dataset Generation Pipeline

The generation process includes:

1. Creating synthetic patient records
2. Generating demographic information
3. Simulating clinical measurements
4. Calculating diabetes risk scores
5. Introducing realistic missing values
6. Exporting the final dataset

---

## Generated Features

Depending on the configuration, generated records may include:

- Age
- Gender
- Body Mass Index (BMI)
- Blood Pressure
- Blood Glucose Level
- HbA1c
- Cholesterol
- Physical Activity
- Smoking Status
- Family History
- Diabetes Risk Score
- Diabetes Status

---

## Applications

- Machine Learning
- Healthcare Analytics
- Predictive Modeling
- Academic Research
- Educational Projects
- Data Preprocessing Practice
- Synthetic Data Generation

---

## Technologies Used

- Python
- Pandas
- NumPy
- Faker
- Random
- Scikit-learn (Optional)

---

## Dataset

The synthetic dataset generated using this repository is publicly available on Kaggle.

**Kaggle Dataset:**  
**https://www.kaggle.com/datasets/mobeenfatimah/diabetes-risk-prediction-dataset-50k-patients**

---

## Repository Purpose

This repository contains only the source code responsible for generating the synthetic diabetes dataset.

The generated dataset is maintained separately to keep the repository lightweight while allowing users to inspect, modify, and reproduce the complete data generation pipeline.

---

## Contributing

Contributions, suggestions, and improvements are welcome. Feel free to fork the repository and submit a pull request.

---

## License

This project is released under **The Unlicense**.

For more information, see the `LICENSE` file included in this repository.

---

## Citation

If you use this project or the generated dataset in your research or academic work, please consider citing this repository and the associated Kaggle dataset.

---

## Support

If you find this project useful, consider starring the repository on GitHub.
