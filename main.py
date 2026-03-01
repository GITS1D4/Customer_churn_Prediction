from src.eda import run_eda
from src.data_preprocessing import preprocess_data
from src.train_model import train_model
from src.predict import predict

def main():
    # Step 1: EDA (optional – comment after analysis)
    run_eda()

    # Step 2: Preprocess data
    preprocess_data()

    # Step 3: Train model + evaluation
    train_model()

    # Step 4: Prediction demo
    sample_customer = {
        "gender": 1,
        "SeniorCitizen": 0,
        "Partner": 1,
        "Dependents": 0,
        "tenure": 12,
        "PhoneService": 1,
        "MultipleLines": 0,
        "InternetService": 1,
        "OnlineSecurity": 0,
        "OnlineBackup": 1,
        "DeviceProtection": 0,
        "TechSupport": 0,
        "StreamingTV": 1,
        "StreamingMovies": 1,
        "Contract": 0,
        "PaperlessBilling": 1,
        "PaymentMethod": 2,
        "MonthlyCharges": 70.5,
        "TotalCharges": 845.5
    }

    result = predict(sample_customer)
    print(f"🔮 Prediction Result: {result}")

if __name__ == "__main__":
    main()