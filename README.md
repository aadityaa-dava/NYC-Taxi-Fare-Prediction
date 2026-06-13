# NYC Taxi Fare Prediction Using Machine Learning

## Project Overview

Taxi fare estimation is a critical problem for ride-hailing and transportation services, impacting customer pricing transparency, revenue forecasting, and operational planning.

This project develops an end-to-end machine learning solution to predict New York City taxi fares using trip-level transportation data. The project combines data cleaning, exploratory data analysis (EDA), geospatial feature engineering, predictive modeling, and model evaluation to accurately estimate fare amounts based on trip characteristics.

The solution analyzes trip distance, passenger count, pickup and dropoff locations, travel duration, and temporal patterns to build robust fare prediction models.

---

## Resume Highlights

* Built an end-to-end taxi fare prediction pipeline using New York City taxi trip data.
* Performed geospatial feature engineering using pickup and dropoff coordinates.
* Developed multiple regression models including Linear Regression, Random Forest, and XGBoost.
* Applied hyperparameter tuning using GridSearchCV to optimize model performance.
* Evaluated models using RMSE, MAE, and R² metrics.
* Identified key trip attributes influencing fare estimation accuracy.
* Developed a complete machine learning workflow from raw data preparation to model evaluation.

---

## Business Problem

Accurate fare prediction is essential for transportation platforms to:

* Improve customer pricing transparency
* Support demand forecasting
* Optimize operational planning
* Improve route profitability analysis
* Enhance customer trust and satisfaction

The objectives of this project are to:

* Predict taxi fares accurately using trip information
* Analyze factors influencing fare amounts
* Engineer meaningful geospatial and temporal features
* Compare multiple machine learning algorithms
* Develop a reusable fare prediction workflow

---

## Technology Stack

### Programming & Analytics

* Python
* Pandas
* NumPy

### Data Visualization

* Matplotlib
* Seaborn

### Machine Learning

* Scikit-Learn
* XGBoost

### Model Optimization

* GridSearchCV
* Cross Validation

---

## Project Architecture

```text
Raw Taxi Data
        ↓
Data Cleaning
        ↓
Feature Engineering
        ↓
Exploratory Data Analysis
        ↓
Model Training
        ↓
Hyperparameter Tuning
        ↓
Model Evaluation
        ↓
Business Insights
```

---

## Dataset

The project uses New York City taxi trip data containing:

* Pickup Datetime
* Dropoff Datetime
* Pickup Coordinates
* Dropoff Coordinates
* Passenger Count
* Trip Distance
* Fare Amount

### Target Variable

```text
Fare Amount
```

The objective is to predict the final fare charged for each taxi trip.

---

## Project Workflow

### Notebook 01 – Data Cleaning

Performed:

* Missing value handling
* Invalid passenger count removal
* Outlier detection
* Invalid coordinate removal
* Data validation

---

### Notebook 02 – Feature Engineering

Created:

* Trip Duration
* Hour of Day
* Day of Week
* Month
* Manhattan Distance
* Geospatial Features

---

### Notebook 03 – Exploratory Data Analysis

Performed:

* Fare distribution analysis
* Distance versus fare analysis
* Temporal trend analysis
* Passenger count analysis
* Correlation analysis

---

### Notebook 04 – Model Training

Developed:

* Linear Regression
* Random Forest Regressor
* XGBoost Regressor

Performed:

* Train-Test Split
* Feature Scaling
* Model Evaluation

---

### Notebook 05 – Hyperparameter Tuning

Applied:

* GridSearchCV
* Parameter optimization
* Model comparison

---

### Notebook 06 – Evaluation & Insights

Generated:

* RMSE analysis
* MAE analysis
* R² comparison
* Residual analysis
* Business insights

---

## Feature Engineering

### Geospatial Features

The project incorporates location-based features including:

* Pickup Latitude
* Pickup Longitude
* Dropoff Latitude
* Dropoff Longitude
* Manhattan Distance

### Temporal Features

Generated:

* Hour of Day
* Day of Week
* Month
* Trip Duration

These features significantly improved model performance.

---

## Machine Learning Models

### Linear Regression

Used as a baseline model for fare prediction.

### Random Forest Regressor

Captured non-linear relationships between trip attributes and fare amounts.

### XGBoost Regressor

Provided the strongest predictive performance through gradient boosting techniques.

---

## Model Evaluation

Evaluation metrics included:

### Root Mean Squared Error (RMSE)

Measures prediction error magnitude.

### Mean Absolute Error (MAE)

Measures average prediction deviation.

### R² Score

Measures variance explained by the model.

### Residual Analysis

Evaluates prediction stability and model bias.

---

## Key Insights

### Distance Is the Strongest Fare Driver

Trip distance exhibited the highest correlation with fare amount.

### Temporal Patterns Affect Pricing

Fare amounts varied based on:

* Time of Day
* Day of Week
* Traffic Patterns

### Geospatial Features Improve Accuracy

Location-based features significantly improved fare prediction performance compared to models using only distance and passenger counts.

### XGBoost Delivered the Best Performance

Gradient boosting models outperformed traditional linear approaches and captured complex interactions among trip features.

---

## Repository Structure

```text
NYC-Taxi-Fare-Prediction/

├── data/
│   ├── raw/
│   ├── processed/
│   └── modeling/
│
├── notebooks/
│   ├── 01_data_cleaning.ipynb
│   ├── 02_feature_engineering.ipynb
│   ├── 03_exploratory_data_analysis.ipynb
│   ├── 04_model_training.ipynb
│   ├── 05_hyperparameter_tuning.ipynb
│   └── 06_evaluation_and_insights.ipynb
│
├── models/
│   └── best_taxi_fare_model.pkl
│
├── reports/
│   ├── residual_analysis.png
│   ├── model_comparison.png
│   └── project_report.md
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Business Impact

This project demonstrates how machine learning can be used to:

* Improve fare estimation accuracy
* Support pricing optimization
* Enhance transportation analytics
* Improve customer experience
* Enable data-driven decision making in mobility services

---

## Future Improvements

Potential enhancements include:

* Real-time fare prediction API
* Interactive dashboard development
* Route optimization integration
* Traffic and weather data integration
* Deep learning models
* Cloud deployment using AWS

---

## Author

**Aadityaa Dava**

Data Analytics | Business Intelligence | Machine Learning
