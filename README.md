# 🚕 NYC Taxi Fare Prediction Model  
Predicting taxi fares in New York City using machine learning, feature engineering, and exploratory data analysis.  
## 🧰 Tech Stack  
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Jupyter Notebook](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?logo=matplotlib&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?logo=scikit-learn&logoColor=white)  
## 📌 Project Overview  
This project predicts taxi fares in New York City using real-world trip attributes such as distance, passenger count, timestamps, and geolocation coordinates.  
It demonstrates:  
- Real-world dataset cleaning  
- Geospatial feature engineering  
- Machine learning model building  
- Hyperparameter tuning  
- Evaluation through RMSE and residual analysis  
## 📊 Dataset  
A sample dataset is used for demonstration in GitHub.  
**Columns Included:**
- pickup datetime  
- dropoff datetime  
- pickup latitude/longitude  
- dropoff latitude/longitude  
- passenger count  
- trip distance  
- fare amount *(target variable)*  
## 🏗️ Workflow  
### **1️⃣ Data Cleaning**  
- Removed null rows  
- Removed invalid passenger counts  
- Removed zero/negative fares  
- Removed invalid geospatial coordinates  
- Added trip duration  
### **2️⃣ Exploratory Data Analysis (EDA)**  
- Distribution of fares  
- Visualizing distance vs fare  
- Day/time patterns  
- Pickup/dropoff zones  
### **3️⃣ Feature Engineering**  
- Hour of day  
- Day of week  
- Manhattan distance  
- Trip duration  
### **4️⃣ Model Training**  
Trained multiple regression models:  
- Linear Regression  
- Random Forest Regressor  
- XGBoost Regressor  
### **5️⃣ Hyperparameter Tuning**  
Used **GridSearchCV** to optimize model performance.
### **6️⃣ Evaluation Metrics**  
- RMSE  
- MAE  
- R² Score  
- Residual plots  
## 📈 Results  
- Geospatial + time-based features significantly boosted model accuracy  
- **XGBoost** delivered the best RMSE  
- Residual plots show stable, well-distributed errors  
- Model generalizes well for sample data  
## 📁 Repository Structure  
NYC-Taxi-Fare-Prediction/  
│  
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
## 📬 Author  
**Aadityaa Dava**  
Graduate Student – Data Science, UMBC  
