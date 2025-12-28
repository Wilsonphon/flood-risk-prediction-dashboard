# 🌊 Flood Risk Prediction for Community Preparedness

**Final Year Project (FYP) – 2025**
Bachelor of Computer Science (Hons) – Data Analytics
SDG 11: *Sustainable Cities and Communities*

---

## 📌 Project Overview

This project presents an **interactive flood risk prediction dashboard** developed as part of a Final Year Project.
It demonstrates how **urban flood risk factors** collectively influence **predicted flood probability** using a machine learning model.

The system is designed for **exploratory analysis, awareness building, and decision support**, particularly for **urban planners, disaster managers, and community stakeholders**.

---

## 🎯 Objectives

1. Develop a regression-based machine learning model to predict flood probability.
2. Improve model performance using **feature engineering**.
3. Interpret flood risk factors using **Explainable AI (SHAP)**.
4. Deploy an **interactive dashboard** to simulate flood risk scenarios.
5. Align findings with **community preparedness and SDG 11**.

---

## 📊 Dataset

* **Type:** Synthetic urban flood risk dataset
* **Observations:** >1 million rows
* **Features:** 21 predictors covering:

  * Environmental factors (e.g., MonsoonIntensity, ClimateChange)
  * Infrastructure factors (e.g., DrainageSystems, DamsQuality)
  * Socio-economic factors (e.g., Encroachments, Urbanization)
* **Target variable:** `FloodProbability` (continuous value between 0 and 1)

> ⚠️ Note: The dataset is synthetic and used strictly for academic experimentation.

---

## 🧠 Model Development

### Machine Learning Models Tested

* Random Forest Regressor
* Gradient Boosting Regressor
* **CatBoost Regressor (Final Selected Model)**

### Feature Engineering

A cumulative feature named **`row_sum`** was introduced:

```text
row_sum = sum of all numerical flood risk predictors
```

This feature captures **aggregate flood risk intensity** and significantly improved model performance.

---

## 📈 Model Performance (Final CatBoost Model)

| Metric | Value    |
| ------ | -------- |
| RMSE   | ≈ 0.0186 |
| MAE    | ≈ 0.0145 |
| R²     | ≈ 0.867  |

Evaluation was conducted using **5-fold cross-validation**.

---

## 🔍 Explainable AI (SHAP)

The project uses **SHAP (SHapley Additive exPlanations)** to:

* Identify **globally important flood risk factors**
* Explain **how cumulative risk (row_sum)** influences predictions
* Improve transparency and interpretability of model decisions

### Key Insights

* `row_sum` is the most influential feature
* Encroachments, MonsoonIntensity, and Infrastructure-related factors strongly affect flood risk
* Individual features contribute additively to flood probability

---

## 🖥️ Interactive Dashboard

The Streamlit dashboard allows users to:

* Select **risk scenario presets**
* Adjust key flood risk factors via sliders
* View:

  * Predicted Flood Probability
  * Cumulative Risk Score
  * Risk classification (Low / Moderate / High)
* Receive **preparedness recommendations**
* Explore **SHAP visualisations**

### Dashboard Features

* Risk band visualisation
* Threshold awareness indicators
* Visual preparedness recommendations
* SHAP summary & dependence plots

---

## 🗂️ Project Structure

```
FYP_CODE/
│
├── dashboard/
│   └── app.py                 # Streamlit dashboard
│
├── models/
│   └── final_catboost_row_sum.cbm
│
├── artifacts/
│   └── feature_columns.json
│
├── figures/
│   ├── shap_summary.png
│   └── shap_dependence_row_sum.png
│
├── notebooks/
│   └── model_training.ipynb
│
├── requirements.txt
└── README.md
```

---

## 🚀 Running the Dashboard Locally

### 1️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 2️⃣ Run Streamlit app

```bash
streamlit run dashboard/app.py
```

---

## 🌍 SDG Alignment

This project supports **SDG 11: Sustainable Cities and Communities** by:

* Promoting flood risk awareness
* Supporting urban resilience planning
* Encouraging data-driven disaster preparedness

---

## ⚠️ Disclaimer

This system is an **academic prototype**.
Predictions are intended for **educational and exploratory purposes only** and should **not** be used for real-world flood forecasting.

---

## 👤 Author

**Wilson Phon Keng Meng**
Final Year Project – 2025
Asia Pacific University of Technology & Innovation (APU)

