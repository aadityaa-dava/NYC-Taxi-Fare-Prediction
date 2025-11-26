import pandas as pd
import numpy as np
from datetime import datetime

def load_data(path):
    """Loads raw NYC taxi data."""
    df = pd.read_csv(path)
    return df

def clean_data(df):
    """Cleans dataset by removing invalid and extreme values."""
    
    # Drop missing values
    df = df.dropna()

    # Remove invalid passenger counts
    df = df[(df['passenger_count'] > 0) & (df['passenger_count'] < 7)]

    # Remove zero or negative fares
    df = df[df['fare_amount'] > 0]

    # Remove invalid coordinates
    df = df[(df['pickup_latitude'].between(40.5, 41)) &
            (df['pickup_longitude'].between(-74.5, -73.5)) &
            (df['dropoff_latitude'].between(40.5, 41)) &
            (df['dropoff_longitude'].between(-74.5, -73.5))]

    # Convert datetime
    df['pickup_datetime'] = pd.to_datetime(df['pickup_datetime'])
    df['dropoff_datetime'] = pd.to_datetime(df['dropoff_datetime'])

    # Add trip duration in minutes
    df['trip_duration'] = (df['dropoff_datetime'] - df['pickup_datetime']).dt.total_seconds() / 60
    df = df[df['trip_duration'] > 0]

    return df

def save_cleaned_data(df, output_path):
    """Saves cleaned data to CSV."""
    df.to_csv(output_path, index=False)

if __name__ == "__main__":
    raw_path = "/Users/aadityaa17/Desktop/NYC-Taxi-Fare-Prediction/data/sample_data.csv"
    cleaned_path = "/Users/aadityaa17/Desktop/NYC-Taxi-Fare-Prediction/data/cleaned_data.csv"

    print("Loading dataset...")
    df = load_data(raw_path)

    print("Cleaning dataset...")
    df_cleaned = clean_data(df)

    print(f"Saving cleaned dataset to {cleaned_path}...")
    save_cleaned_data(df_cleaned, cleaned_path)

    print("Data cleaning complete!")
