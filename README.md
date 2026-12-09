# Customer Intelligence & Prediction System

## 🚀 Live Demo

[Click Here to View Live Project](https://customer-intelligence-ml-mqp74avyivw8zxgqimgvot.streamlit.app/)


## Project Overview
An end-to-end Machine Learning project that predicts customer churn using customer information and service details.

The system helps identify customers who are likely to leave a service and classifies them into different risk levels.

## Problem Statement
Customer churn is a major challenge for businesses. This project uses Machine Learning to analyze customer data and predict the likelihood of customers leaving a service.

## Objectives
- Predict customer churn.
- Calculate churn probability.
- Classify customers into Low, Medium, and High Risk.
- Maintain prediction history.
- Display analytics through an interactive dashboard.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Streamlit
- Matplotlib
- Joblib
- Jupyter Notebook

## Machine Learning Models
- Logistic Regression
- Random Forest
- XGBoost

XGBoost was selected for the prediction application after model evaluation.

## Key Features
- Customer churn prediction
- Churn probability calculation
- Risk level classification
- Prediction history
- CSV history storage
- Interactive analytics dashboard

## Project Structure
```text
Customer-Intelligence-ML/
│
├── app/
│   └── app.py
│
├── models/
│   ├── feature_columns.pkl
│   ├── xgboost_churn_model.pkl
│   └── .gitkeep
│
├── notebooks/
│   └── 01_Data_Exploration.ipynb
│
├── .gitignore
├── requirements.txt
└── README.md

## How to Run the Project

1. Clone the repository:
```bash
git clone https://github.com/virajadhav3135-cloud/Customer-Intelligence-ML.git
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the Streamlit application:
```bash
streamlit run app/app.py
```

## Risk Classification
- Low Risk: Churn probability below 30%
- Medium Risk: Churn probability from 30% to below 60%
- High Risk: Churn probability 60% or above

## Future Scope
- Deploy the application online.
- Add more customer analytics.
- Improve model performance.
- Integrate real-time customer data.

## Author
**Viraj Santosh Jadhav**

AI & ML Student | Aspiring Machine Learning Engineer
