import pickle
import pandas as pd

def predict(input_data):
    with open("model/churn_model.pkl", "rb") as file:
        model = pickle.load(file)

    df = pd.DataFrame([input_data])
    prediction = model.predict(df)

    return "Churn" if prediction[0] == 1 else "Not Churn"