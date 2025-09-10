Air Quality Prediction Project 🌫️🌆

📌 Project Overview

The Air Quality Prediction project aims to analyze and predict air pollution levels in cities using historical air quality data.
By leveraging machine learning models, the project predicts the Air Quality Index (AQI) and categorizes it into predicted AQI buckets, helping cities monitor and manage air pollution for healthier living.

This project is useful for environmental monitoring, public health awareness, and smart city planning.

🎯 Objectives

Predict Air Quality Index (AQI) based on air pollutant levels.

Categorize AQI into predicted buckets (e.g., Good, Moderate, Poor).

Compare predicted vs actual AQI to evaluate model performance.

Provide insights for air quality management in urban areas.

📂 Dataset

The dataset contains air pollutant measurements and AQI information for multiple cities.
Key columns include:

Column Name	Description
City	Name of the city
PM2.5	Fine particulate matter (μg/m³)
PM10	Coarse particulate matter (μg/m³)
NO	Nitric oxide (μg/m³)
NO2	Nitrogen dioxide (μg/m³)
NOx	Nitrogen oxides (μg/m³)
NH3	Ammonia concentration (μg/m³)
CO	Carbon monoxide (mg/m³)
SO2	Sulfur dioxide (μg/m³)
O3	Ozone concentration (μg/m³)
Benzene	Benzene concentration (μg/m³)
Toluene	Toluene concentration (μg/m³)
Xylene	Xylene concentration (μg/m³)
AQI	Air Quality Index value
Predicted_AQI_Bucket	AQI category predicted by the model
Actual_AQI_Bucket	Actual AQI category for validation

Files in the repository:

01_AQI.ipynb → Data preprocessing and analysis

02_AQI_Inverse_Transform.ipynb → Label inverse transform and results

city_day.csv → Raw air quality data

output.csv → Predicted AQI and actual bucket comparison

⚙️ Tech Stack

Programming Language: Python 🐍

Libraries: Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, Joblib

Environment: Jupyter Notebook / VS Code

📊 Project Workflow

Data Preprocessing

Handle missing values and outliers

Encode categorical variables (City, AQI Bucket)

Normalize numeric features

Exploratory Data Analysis (EDA)

Visualize pollutant trends across cities

Correlation analysis between pollutants and AQI

Model Building

Split dataset into training and testing sets

Train models such as:

Random Forest Regressor

Gradient Boosting

Linear Regression

Select the best model for AQI prediction

Model Evaluation

Metrics: MAE, RMSE, R² score

Compare Predicted vs Actual AQI Bucket

Prediction & Output

Generate predicted AQI buckets

Save results in output.csv for city-wise analysis

🚀 Features

Predict AQI accurately for multiple cities

Categorize air quality into easy-to-understand buckets

Provide insights for environmental monitoring

Scalable solution for continuous air quality prediction

📌 Future Enhancements

Integrate real-time air sensor data

Deploy as a web dashboard for city monitoring

Improve accuracy using deep learning models

Incorporate weather and traffic data for better predictions
