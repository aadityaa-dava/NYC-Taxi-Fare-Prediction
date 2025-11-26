import pandas as pd
import joblib
from sklearn.metrics import root_mean_squared_error

def load_data(path):
    return pd.read_csv(path)

def load_model(path):
    return joblib.load(path)

def evaluate(model, df):
    """Runs evaluation on the entire cleaned dataset."""
    df['hour'] = pd.to_datetime(df['pickup_datetime']).dt.hour
    df['day_of_week'] = pd.to_datetime(df['pickup_datetime']).dt.dayofweek

    features = [
        'trip_distance', 'passenger_count', 'trip_duration',
        'pickup_latitude', 'pickup_longitude',
        'dropoff_latitude', 'dropoff_longitude',
        'hour', 'day_of_week'
    ]

    X = df[features]
    y = df['fare_amount']

    predictions = model.predict(X)
    rmse = root_mean_squared_error(y, predictions)

    print("*-*Evaluation Results:*-*")
    print(f"RMSE: {rmse:.3f}")

if __name__ == "__main__":
    cleaned_path = "/Users/aadityaa17/Desktop/NYC-Taxi-Fare-Prediction/data/cleaned_data.csv"
    model_path = "/Users/aadityaa17/Desktop/NYC-Taxi-Fare-Prediction/models/best_model.pkl"

    print("Loading dataset...")
    df = load_data(cleaned_path)

    print("Loading trained model...")
    model = load_model(model_path)

    print("Evaluating model...")
    evaluate(model, df)