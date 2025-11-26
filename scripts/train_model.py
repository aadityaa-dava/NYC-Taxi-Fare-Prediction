import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
from sklearn.ensemble import RandomForestRegressor
import joblib

def load_cleaned_data(path):
    """Loads cleaned taxi data."""
    df = pd.read_csv(path)
    return df

def prepare_features(df):
    """Prepares features by removing non-numeric & target."""
    df['hour'] = pd.to_datetime(df['pickup_datetime']).dt.hour
    df['day_of_week'] = pd.to_datetime(df['pickup_datetime']).dt.dayofweek

    # Select features
    features = [
        'trip_distance', 'passenger_count', 'trip_duration',
        'pickup_latitude', 'pickup_longitude',
        'dropoff_latitude', 'dropoff_longitude',
        'hour', 'day_of_week'
    ]

    X = df[features]
    y = df['fare_amount']
    return X, y

def train_rf_model(X, y):
    """Trains a Random Forest model."""
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestRegressor(
        n_estimators=200,
        max_depth=12,
        random_state=42
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    rmse = mean_squared_error(y_test, predictions, squared=False)

    print("Model RMSE:", rmse)
    return model

def save_model(model, output_path):
    """Saves trained model."""
    joblib.dump(model, output_path)

if __name__ == "__main__":
    cleaned_path = "/Users/aadityaa17/Desktop/NYC-Taxi-Fare-Prediction/data/cleaned_data.csv"
    model_path = "/Users/aadityaa17/Desktop/NYC-Taxi-Fare-Prediction/models/best_model.pkl"

    print("Loading cleaned data...")
    df = load_cleaned_data(cleaned_path)

    print("Preparing features...")
    X, y = prepare_features(df)

    print("Training Random Forest model...")
    model = train_rf_model(X, y)

    print(f"Saving model to {model_path}...")
    save_model(model, model_path)

    print("Training complete!")