# 💙 CARE – Customer Analytics and Retention Engine

### AI-Powered Customer Churn Prediction and Intelligent Retention Recommendation System

## 1. Project Overview

CARE (Customer Analytics and Retention Engine) is a customer analytics project developed to identify customers who are likely to leave a telecom service.

The project combines Data Analytics, SQL, Machine Learning, and Explainable AI concepts to understand customer behaviour, predict churn risk, and provide retention recommendations.

A Streamlit web application allows users to enter customer details and receive churn predictions.

## 2. Problem Statement

Customer churn is a major challenge for businesses. Losing customers can affect revenue and long-term business growth.

This project aims to analyse customer data, identify factors influencing churn, predict customer churn probability, and recommend suitable retention actions.

## 3. Project Objectives

- Analyse customer behaviour and churn patterns.
- Clean and prepare customer data.
- Perform Exploratory Data Analysis (EDA).
- Generate business insights using SQL.
- Build a Machine Learning model for churn prediction.
- Identify important churn-influencing factors.
- Provide customer retention recommendations.
- Develop an interactive Streamlit application.

## 4. Dataset

**Dataset:** IBM Telco Customer Churn Dataset

- Total records: 7,043
- Total columns: 21
- Target variable: Churn
- Churn categories: Yes and No

The dataset contains customer information, tenure, contract type, internet services, payment methods, monthly charges, and total charges.

## 5. Technologies Used

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Database | SQL |
| Machine Learning | Scikit-learn |
| Model Storage | Joblib |
| Web Application | Streamlit |
| Development Environment | VS Code, Jupyter Notebook |
| Version Control | Git and GitHub |

## 6. Project Workflow

1. Dataset collection
2. Data cleaning and preprocessing
3. Exploratory Data Analysis
4. SQL-based analysis
5. Machine Learning model development
6. Churn prediction
7. Explainable AI analysis
8. Retention recommendation generation
9. Streamlit application development
10. Application testing and documentation

## 7. Key Business Insights

- Month-to-month contract customers show higher churn.
- Customers with shorter tenure are more likely to churn.
- Customers with higher monthly charges show greater churn tendency.
- Fiber optic customers have a higher churn rate than DSL customers in this dataset.
- Electronic check users show comparatively higher churn.
- Customers without online security and technical support show higher churn.

## 8. Machine Learning Model

A Logistic Regression model was developed to predict customer churn.

The model generates churn probabilities and classifies customers into:

- Low Risk
- Medium Risk
- High Risk

### Model Evaluation

| Evaluation Metric | Result |
|---|---:|
| Accuracy | 80.55% |
| Precision | 65.72% |
| Recall | 55.88% |
| F1-score | 60.40% |

## 9. CARE Application Features

The CARE Streamlit application provides:

- Customer information input.
- Machine Learning-based churn prediction.
- Churn probability display.
- Customer risk classification.
- Retention recommendations.
- Feature importance visualization.

## 10. CARE Application Screenshots

The following screenshots demonstrate the CARE application's interface and functionality.

![CARE Application Screenshot 1](images/Screenshot%202026-12-13%20102506.png)

![CARE Application Screenshot 2](images/Screenshot%202026-12-13%20102529.png)

![CARE Application Screenshot 3](images/Screenshot%202026-12-13%20102600.png)

![CARE Application Screenshot 4](images/Screenshot%202026-12-13%20102610.png)

![CARE Application Screenshot 5](images/Screenshot%202026-12-13%20102625.png)

![CARE Application Screenshot 6](images/Screenshot%202026-12-13%20102639.png)

## 11. Retention Recommendations

Based on the predicted customer risk category, CARE provides suggestions to help businesses improve customer retention.

Examples include:

- Customer engagement.
- Customer satisfaction monitoring.
- Personalized retention offers.
- Proactive customer support.

## 12. Project Structure

```text
customer-churn-prediction-analysis/
│
├── data/
├── dashboard/
├── images/
├── models/
│   └── care_churn_model.pkl
├── notebooks/
├── processed/
├── reports/
├── sql/
├── src/
│
├── app.py
├── README.md
└── requirements.txt
```

## 13. How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/shindeaishwarya417-maker/customer-churn-prediction-analysis.git
```

### Step 2: Open the Project Folder

```bash
cd customer-churn-prediction-analysis
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Application

```bash
python -m streamlit run app.py
```

The CARE application will open in your web browser.

## 14. Project Outcome

CARE demonstrates how Data Analytics and Machine Learning can be combined to understand customer churn behaviour, predict customer risk, and support business retention decisions through an interactive application.

## 15. Future Enhancements

- Improve model performance through additional experimentation.
- Explore advanced Machine Learning algorithms.
- Integrate real-time customer data.
- Enhance dashboard analytics.
- Deploy the application online.

## 16. Author

**Aishwarya Shinde**

B.Tech – Computer Science and Engineering

**Project:** CARE – Customer Analytics and Retention Engine
