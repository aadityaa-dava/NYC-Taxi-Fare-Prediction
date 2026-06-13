# NYC Taxi Fare Prediction Using Machine Learning

## Project Overview

Accurate taxi fare prediction is critical for ride-hailing platforms, transportation analytics, and customer pricing transparency. Fare amounts are influenced by multiple factors including trip distance, passenger count, travel duration, pickup and dropoff locations, and time-based travel patterns.

This project develops an end-to-end machine learning solution to predict New York City taxi fares using trip-level data. The project combines data cleaning, feature engineering, exploratory data analysis (EDA), geospatial analytics, machine learning modeling, and model evaluation to generate accurate fare estimates.

The solution leverages trip metadata, temporal attributes, and geographic coordinates to identify key fare-driving factors and build a predictive pricing model.

---

## Business Problem

Taxi fare estimation plays an important role in transportation services and customer experience.

Traditional fare calculation methods may not fully capture the influence of:

* Trip distance
* Traffic-related travel duration
* Pickup and dropoff locations
* Time-of-day travel patterns
* Passenger counts
* Geographic route characteristics

The objectives of this project are to:

* Predict taxi fares accurately using trip-level features.
* Identify the key drivers of fare amounts.
* Engineer geospatial and temporal features for improved predictions.
* Build and evaluate machine learning regression models.
* Generate insights into transportation pricing behavior.

---

## Technology Stack

### Programming & Analytics

* Python
* Pandas
* NumPy

### Data Visualization

* Matplotlib

### Machine Learning

* Scikit-Learn
* Random Forest Regressor

### Model Persistence

* Joblib

---

## Project Architecture

```text
Raw Taxi Trip Data
        ↓
Data Cleaning
        ↓
Feature Engineering
        ↓
Exploratory Data Analysis
        ↓
Model Training
        ↓
Model Evaluation
        ↓
Fare Prediction Model
```

---

## Dataset

The project uses New York City taxi trip data containing:

* Pickup Datetime
* Dropoff Datetime
* Pickup Latitude
* Pickup Longitude
* Dropoff Latitude
* Dropoff Longitude
* Passenger Count
* Trip Distance
* Fare Amount

### Target Variable

```text
fare_amount
```

### Engineered Features

The following features were created to improve predictive performance:

* Trip Duration
* Pickup Hour
* Day of Week
* Manhattan Distance
* Geospatial Coordinates
* Passenger Count
* Trip Distance

---

## Project Workflow

### Notebook 01 - Data Cleaning

* Removed missing values
* Removed invalid passenger counts
* Removed unrealistic fare values
* Removed invalid geographic coordinates
* Prepared clean dataset for analysis

### Notebook 02 - Feature Engineering

* Created trip duration feature
* Extracted pickup hour
* Extracted day of week
* Calculated Manhattan distance
* Generated final modeling dataset

### Notebook 03 - Model Training

* Feature selection
* Train-test split
* Random Forest Regression
* Model training and prediction
* Model persistence using Joblib

### Notebook 04 - Model Evaluation

* RMSE evaluation
* Residual analysis
* Prediction error assessment
* Model performance validation

---

## Machine Learning Model

### Selected Model

**Random Forest Regressor**

Model Configuration:

```python
RandomForestRegressor(
    n_estimators=200,
    max_depth=12,
    random_state=42
)
```

---

## Model Performance

### Evaluation Results

| Metric       | Value |
| ------------ | ----- |
| Test RMSE    | 1.16  |
| Overall RMSE | 0.98  |

### Why RMSE?

Root Mean Squared Error (RMSE) measures the average prediction error magnitude and is commonly used for regression problems.

Lower RMSE indicates better predictive performance.

---

## Key Predictive Features

The strongest contributors to fare prediction include:

1. Trip Distance
2. Trip Duration
3. Manhattan Distance
4. Pickup Hour
5. Pickup & Dropoff Coordinates
6. Passenger Count
7. Day of Week

These variables collectively capture travel behavior, route characteristics, and temporal demand patterns.

---

## Business Insights

### Distance Drives Fare Pricing

Longer trips consistently generate higher fare amounts, making trip distance the most influential predictor.

### Travel Duration Impacts Cost

Trips with longer durations generally produce higher fares due to increased travel time and potential traffic conditions.

### Geographic Location Matters

Pickup and dropoff coordinates significantly influence fare estimation because different routes and neighborhoods exhibit varying travel characteristics.

### Temporal Features Improve Accuracy

Fare patterns vary across:

* Morning rush hours
* Evening peak periods
* Weekdays
* Weekends

Incorporating time-based features improves model performance.

---

## Residual Analysis

Residual analysis was performed to evaluate prediction quality.

### Findings

* Prediction errors are centered around zero.
* No major systematic prediction bias was observed.
* Model demonstrates stable performance across the dataset.
* Random Forest effectively captures nonlinear fare relationships.

---

## Results

### Residual Analysis

![Residual Plot](results/residual_plot.png)

---

## Saved Model

The trained model is stored as:

```text
models/best_model.pkl
```

The model can be loaded for future predictions and deployment using Joblib.

---

## Project Structure

```text
NYC-Taxi-Fare-Prediction/

├── data/
│   ├── sample_data.csv
│   ├── cleaned_data.csv
│   └── engineered_data.csv
│
├── notebooks/
│   ├── 01_data_cleaning.ipynb
│   ├── 02_feature_engineering.ipynb
│   ├── 03_model_training.ipynb
│   └── 04_evaluation.ipynb
│
├── scripts/
│   ├── prepare_data.py
│   ├── train_model.py
│   └── evaluate_model.py
│
├── models/
│   └── best_model.pkl
│
├── results/
│   ├── residual_plot.png
│   └── rmse_scores.txt
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Business Impact

This solution demonstrates how machine learning and geospatial analytics can be applied to:

* Improve fare estimation accuracy.
* Support transportation pricing strategies.
* Enhance customer pricing transparency.
* Analyze fare-driving trip characteristics.
* Build predictive models for mobility analytics applications.

---

## Future Improvements

Potential enhancements include:

* XGBoost implementation
* Hyperparameter optimization
* Cross-validation framework
* Real-time fare prediction API
* Interactive dashboard development
* Model deployment using Flask or FastAPI
* Advanced geospatial route analysis

---

## Author

**Aadityaa Dava**

Data Analytics | Business Intelligence | Machine Learning | Predictive Analytics
