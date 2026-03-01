# 📊 Customer Churn Prediction using Machine Learning

## 📌 Overview
Customer churn is a critical business problem where companies aim to identify customers who are likely to stop using their services.  
This project implements an **end-to-end machine learning pipeline** to analyze customer behavior, train a predictive model, and evaluate churn risk using real-world telecom data.

The project demonstrates **data analysis, preprocessing, model training, evaluation, and prediction** with a clean, modular structure.

---

## 🎯 Problem Statement
Customer retention is more cost-effective than customer acquisition.  
The objective of this project is to **predict whether a customer will churn** based on demographic details, service usage, and billing information, enabling businesses to take proactive retention measures.

---

## 📂 Dataset
- **Dataset Name:** Telco Customer Churn Dataset  
- **Source:** IBM / Kaggle  
- **Target Variable:** `Churn` (Yes / No)

### Key Features
- Customer demographics (gender, senior citizen, dependents)
- Service usage (internet service, streaming, security features)
- Contract and billing information
- Monthly and total charges

---

## 🔍 Exploratory Data Analysis (EDA)
Exploratory Data Analysis (EDA) is performed to understand customer characteristics and churn behavior.

### Visual Insights Include:
- Gender distribution  
- Senior citizen distribution  
- Partner and dependents distribution  
- Churn vs contract type  
- Monthly charges vs churn  

These insights help in understanding patterns and validating feature importance before model training.

---

## 🧼 Data Preprocessing
The preprocessing stage includes:
- Removing irrelevant columns (e.g., `customerID`)
- Handling missing and invalid values
- Converting numerical fields to proper formats
- Encoding categorical variables
- Creating a clean, ML-ready dataset

---

## 🤖 Model Training
- **Algorithm Used:** Random Forest Classifier  
- **Train-Test Split:** 80% training, 20% testing  
- The trained model is saved using `pickle` for reuse

---

## 📈 Model Evaluation
To ensure reliable performance, the model is evaluated using:
- Accuracy score  
- Confusion Matrix  
- ROC Curve and AUC score  

These metrics provide insights into classification performance and error distribution.

---

## 🔮 Prediction
The trained model can predict whether a new customer is likely to churn based on input features.  
A sample prediction is demonstrated through the main execution pipeline.

---

## ⚙️ Tech Stack
- Python  
- Pandas  
- NumPy  
- Scikit-learn  
- Matplotlib  
- Seaborn  

---

## ▶️ How to Run the Project

### 1️⃣ Create and activate a virtual environment
```bash
python -m venv venv
venv\Scripts\activate      # Windows

### 2️⃣ Install dependencies
```bash
pip install -r requirements.txt

### 3️⃣ Run the complete pipeline
```bash
python main.py

### Execution Flow
- Displays exploratory data analysis (EDA) visualizations  
- Generates the processed dataset  
- Trains the machine learning model  
- Shows confusion matrix and ROC curve  
- Saves the trained model  
- Outputs a churn prediction  

---

## 📌 Key Learning Outcomes
- Understanding real-world churn prediction problems  
- Performing exploratory data analysis  
- Feature engineering and preprocessing  
- Model training and evaluation  
- Structuring production-ready machine learning projects  

---

## 🚀 Future Enhancements
- Save and reuse encoders for real-time prediction  
- Perform hyperparameter tuning for better model performance  
- Deploy the model as a web application using Flask or Streamlit  
- Add cross-validation and feature importance analysis  

---

## 🧑‍💼 Author
**Rohini Sharanya P**  
Machine Learning & Data Science Enthusiast  

---

⭐ If you find this project useful, feel free to star the repository!
