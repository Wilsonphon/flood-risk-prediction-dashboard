#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# # version 3 with latest gpt edit and  recommendations 
# import streamlit as st
# import pandas as pd
# import json
# from catboost import CatBoostRegressor

# # ===============================
# # Page configuration
# # ===============================
# st.set_page_config(
#     page_title="Flood Risk Prediction Dashboard",
#     layout="wide"
# )

# st.title("🌊 Flood Risk Prediction Dashboard")

# st.write(
#     "This dashboard is an academic prototype developed as part of a Final Year Project that demonstrates how cumulative flood risk factors influence "
#     "predicted flood probability using a trained machine learning model. "
#     "It is intended for exploratory analysis, awareness building and educational purposes only."
# )

# # ===============================
# # Project & Model Overview
# # ===============================
# st.markdown(
#     """
#     <div style="padding: 1rem 1.25rem; 
#                 border-radius: 8px; 
#                 background-color: #111827; 
#                 border: 1px solid #1f2937; 
#                 margin-bottom: 1.5rem;">
#         <h4 style="margin-bottom: 0.4rem;">Project & Model Overview</h4>
#         <p style="font-size: 1.1rem; margin-bottom: 0.2rem;">
#             <b>Dataset:</b> Synthetic urban flood risk dataset with 21 predictors
#             covering environmental, infrastructural, and socio-economic factors.
#         </p>
#         <p style="font-size: 1.1rem; margin-bottom: 0.2rem;">
#             <b>Model:</b> CatBoost Regressor with feature engineering (<i>row_sum</i>)
#             and 5-fold cross-validation.
#         </p>
#         <p style="font-size: 1.1rem; margin-bottom: 0;">
#             <b>Performance:</b> RMSE ≈ <b>0.0186</b> | MAE ≈ <b>0.0145</b> | R² ≈ <b>0.867</b>
#         </p>
#     </div>
#     """,
#     unsafe_allow_html=True
# )

# # ===============================
# # Load model and feature metadata
# # ===============================
# @st.cache_resource
# def load_model():
#     model = CatBoostRegressor()
#     model.load_model("models/final_catboost_row_sum.cbm")
#     return model

# @st.cache_data
# def load_feature_columns():
#     with open("artifacts/feature_columns.json", "r") as f:
#         return json.load(f)

# model = load_model()
# feature_columns = load_feature_columns()

# # ===============================
# # Sidebar: Scenario presets
# # ===============================
# st.sidebar.header("⛈️Flood Risk Scenario Inputs")

# preset = st.sidebar.selectbox(
#     "Select Scenario Preset",
#     [
#         "Custom",
#         "Low Risk Urban Area",
#         "Moderate Risk Scenario",
#         "High Encroachment & Poor Drainage"
#     ]
# )

# preset_values = {
#     "Encroachments": 5.0,
#     "MonsoonIntensity": 5.0,
#     "DrainageSystems": 5.0,
#     "DeterioratingInfrastructure": 5.0
# }

# if preset == "Low Risk Urban Area":
#     preset_values = {
#         "Encroachments": 2.0,
#         "MonsoonIntensity": 4.0,
#         "DrainageSystems": 3.0,
#         "DeterioratingInfrastructure": 3.0
#     }
# elif preset == "Moderate Risk Scenario":
#     preset_values = {
#         "Encroachments": 5.0,
#         "MonsoonIntensity": 6.0,
#         "DrainageSystems": 5.0,
#         "DeterioratingInfrastructure": 5.0
#     }
# elif preset == "High Encroachment & Poor Drainage":
#     preset_values = {
#         "Encroachments": 10.0,
#         "MonsoonIntensity": 8.0,
#         "DrainageSystems": 10.0,
#         "DeterioratingInfrastructure": 8.0
#     }

# st.sidebar.caption(
#     "Adjust the sliders below to simulate different flood risk conditions."
# )

# user_inputs = {}
# for feature in preset_values:
#     user_inputs[feature] = st.sidebar.slider(
#         label=feature,
#         min_value=0.0,
#         max_value=10.0,
#         value=preset_values[feature],
#         step=0.5
#     )

# # ===============================
# # Construct model input
# # ===============================
# input_data = {}

# for col in feature_columns:
#     if col in user_inputs:
#         input_data[col] = user_inputs[col]
#     elif col != "row_sum":
#         input_data[col] = 5.0

# input_data["row_sum"] = sum(
#     input_data[col] for col in feature_columns if col != "row_sum"
# )

# X_input = pd.DataFrame([input_data])

# # ===============================
# # Model prediction
# # ===============================
# prediction = model.predict(X_input)[0]

# # ===============================
# # Risk interpretation
# # ===============================
# if prediction < 0.4:
#     risk_label = "Low Flood Risk"
#     risk_color = "🟢"
# elif prediction < 0.6:
#     risk_label = "Moderate Flood Risk"
#     risk_color = "🟠"
# else:
#     risk_label = "High Flood Risk"
#     risk_color = "🔴"

# # ===============================
# # Flood Risk Indicators
# # ===============================
# st.subheader("🔮Flood Risk Indicators")

# col_left, col_sep, col_right = st.columns([1, 0.05, 1])

# with col_left:
#     st.metric(
#         label="Predicted Flood Probability",
#         value=f"{prediction:.3f}",
#         delta=f"{risk_color} {risk_label}"
#     )
#     st.caption("Values closer to 1 indicate a higher likelihood of flooding.")

# with col_sep:
#     st.markdown(
#         "<div style='height:90px; border-left:1px solid #374151;'></div>",
#         unsafe_allow_html=True
#     )

# with col_right:
#     st.metric(
#         label="Cumulative Risk Score (row_sum)",
#         value=f"{input_data['row_sum']:.1f}"
#     )
#     st.caption("Represents the combined intensity of flood-related risk factors.")

# st.markdown("---")

# # ===============================
# # Preparedness Recommendations
# # ===============================
# st.subheader("📚Preparedness Recommendations")

# if prediction < 0.4:
#     risk_text = "🟢 Low Flood Risk"
#     recommendations = [
#         ("🛠️ Infrastructure Maintenance", "Routine", "🟢"),
#         ("🛣️ Drainage Monitoring", "Normal", "🟢"),
#         ("📢 Community Awareness", "Encourage", "🟢"),
#         ("🚨 Emergency Readiness", "Standby", "🟢"),
#     ]

# elif prediction < 0.6:
#     risk_text = "🟠 Moderate Flood Risk"
#     recommendations = [
#         ("🛠️ Infrastructure Maintenance", "Recommended", "🟠"),
#         ("🛣️ Drainage Performance", "Monitor Closely", "🟠"),
#         ("📢 Community Alerts", "Increase", "🟡"),
#         ("🚨 Emergency Planning", "Prepare", "🟡"),
#     ]

# else:
#     risk_text = "🔴 High Flood Risk"
#     recommendations = [
#         ("🛠️ Infrastructure Inspection", "Urgent", "🔴"),
#         ("🛣️ Drainage Maintenance", "Immediate", "🔴"),
#         ("📢 Public Warnings", "Issue Alerts", "🟠"),
#         ("🚨 Emergency Response", "Activate", "🔴"),
#     ]

# st.markdown(
#     f"""
#     <div style="padding: 1rem 1.25rem;
#                 border-radius: 8px;
#                 background-color: #111827;
#                 border: 1px solid #1f2937;
#                 margin-bottom: 1.2rem;">
#         <h4 style="margin-bottom: 0.6rem;">Risk Level: {risk_text}</h4>
#     """,
#     unsafe_allow_html=True
# )

# for title, status, emoji in recommendations:
#     st.markdown(
#         f"""
#         <div style="display: flex;
#                     justify-content: space-between;
#                     align-items: center;
#                     padding: 0.6rem 0.9rem;
#                     margin-bottom: 0.4rem;
#                     border-radius: 6px;
#                     background-color: #0f172a;
#                     border: 1px solid #1f2937;">
#             <span style="font-size: 1.05rem;">{title}</span>
#             <span style="font-size: 0.95rem;">{emoji} {status}</span>
#         </div>
#         """,
#         unsafe_allow_html=True
#     )

# st.markdown("</div>", unsafe_allow_html=True)
# st.markdown("---")

# # ===============================
# # Explainability section
# # ===============================
# st.subheader("📊Model Explainability (SHAP)")

# st.write(
#     "The visualisations below explain how individual flood risk factors and "
#     "their cumulative effect influence the model’s prediction."
# )

# col1, col2 = st.columns([1.2, 1])

# with col1:
#     st.image(
#         "figures/shap_summary.png",
#         caption="Global Feature Importance (SHAP Summary)",
#         width=650
#     )

# with col2:
#     st.image(
#         "figures/shap_dependence_row_sum.png",
#         caption="Effect of Cumulative Risk (row_sum)",
#         width=650
#     )

# # ===============================
# # Footer
# # ===============================
# st.markdown(
#     """
#     <hr style="margin-top: 2.5rem; margin-bottom: 1rem;">
#     <div style="text-align: center; font-size: 1.2rem; color: #9ca3af;">
#         Flood Probability Prediction for Community Preparedness |
#         Final Year Project 2025 |
#         SDG 11: Sustainable Cities and Communities <br>
#         Model: CatBoost Regressor | Dataset: Synthetic Flood Risk Data
#     </div>
#     """,
#     unsafe_allow_html=True
# )
#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# # version 4 with latest gpt edit and  recommendations (29/12)
# import streamlit as st
# import pandas as pd
# import json
# from catboost import CatBoostRegressor

# # ===============================
# # Page configuration
# # ===============================
# st.set_page_config(
#     page_title="Flood Risk Prediction Dashboard",
#     layout="wide"
# )

# st.title("🌊 Flood Risk Prediction Dashboard")

# st.write(
#     "This dashboard is an academic prototype developed as part of a Final Year Project that demonstrates how cumulative flood risk factors influence "
#     "predicted flood probability using a trained machine learning model. "
#     "It is intended for exploratory analysis, awareness building and educational purposes only."
# )

# # ===============================
# # Project & Model Overview
# # ===============================
# st.markdown(
#     """
#     <div style="padding: 1rem 1.25rem; 
#                 border-radius: 8px; 
#                 background-color: #111827; 
#                 border: 1px solid #1f2937; 
#                 margin-bottom: 1.5rem;">
#         <h4 style="margin-bottom: 0.4rem;">Project & Model Overview</h4>
#         <p style="font-size: 1.1rem; margin-bottom: 0.2rem;">
#             <b>Dataset:</b> Synthetic urban flood risk dataset with 21 predictors
#             covering environmental, infrastructural, and socio-economic factors.
#         </p>
#         <p style="font-size: 1.1rem; margin-bottom: 0.2rem;">
#             <b>Model:</b> CatBoost Regressor with feature engineering (<i>row_sum</i>)
#             and 5-fold cross-validation.
#         </p>
#         <p style="font-size: 1.1rem; margin-bottom: 0;">
#             <b>Performance:</b> RMSE ≈ <b>0.0186</b> | MAE ≈ <b>0.0145</b> | R² ≈ <b>0.867</b>
#         </p>
#     </div>
#     """,
#     unsafe_allow_html=True
# )

# # ===============================
# # Load model and feature metadata
# # ===============================
# @st.cache_resource
# def load_model():
#     model = CatBoostRegressor()
#     model.load_model("models/final_catboost_row_sum.cbm")
#     return model

# @st.cache_data
# def load_feature_columns():
#     with open("artifacts/feature_columns.json", "r") as f:
#         return json.load(f)

# model = load_model()
# feature_columns = load_feature_columns()

# # ===============================
# # Sidebar: Scenario presets
# # ===============================
# st.sidebar.header("⛈️ Flood Risk Scenario Inputs")

# preset = st.sidebar.selectbox(
#     "Select Scenario Preset",
#     [
#         "Custom",
#         "Low Risk Urban Area",
#         "Moderate Risk Scenario",
#         "High Encroachment & Poor Drainage"
#     ]
# )

# preset_values = {
#     "Encroachments": 5.0,
#     "MonsoonIntensity": 5.0,
#     "DrainageSystems": 5.0,
#     "DeterioratingInfrastructure": 5.0
# }

# if preset == "Low Risk Urban Area":
#     preset_values = {
#         "Encroachments": 2.0,
#         "MonsoonIntensity": 4.0,
#         "DrainageSystems": 3.0,
#         "DeterioratingInfrastructure": 3.0
#     }
# elif preset == "Moderate Risk Scenario":
#     preset_values = {
#         "Encroachments": 5.0,
#         "MonsoonIntensity": 6.0,
#         "DrainageSystems": 5.0,
#         "DeterioratingInfrastructure": 5.0
#     }
# elif preset == "High Encroachment & Poor Drainage":
#     preset_values = {
#         "Encroachments": 10.0,
#         "MonsoonIntensity": 8.0,
#         "DrainageSystems": 10.0,
#         "DeterioratingInfrastructure": 8.0
#     }

# st.sidebar.caption(
#     "Adjust the sliders below to simulate different flood risk conditions."
# )

# user_inputs = {}
# for feature in preset_values:
#     user_inputs[feature] = st.sidebar.slider(
#         label=feature,
#         min_value=0.0,
#         max_value=10.0,
#         value=preset_values[feature],
#         step=0.5
#     )

# # ===============================
# # Construct model input
# # ===============================
# input_data = {}

# for col in feature_columns:
#     if col in user_inputs:
#         input_data[col] = user_inputs[col]
#     elif col != "row_sum":
#         input_data[col] = 5.0

# input_data["row_sum"] = sum(
#     input_data[col] for col in feature_columns if col != "row_sum"
# )

# X_input = pd.DataFrame([input_data])

# # ===============================
# # Model prediction
# # ===============================
# prediction = model.predict(X_input)[0]

# # ===============================
# # Risk interpretation (dashboard-calibrated)
# # ===============================
# LOW_THR = 0.48
# HIGH_THR = 0.58

# if prediction < LOW_THR:
#     risk_label = "Low Flood Risk"
#     risk_color = "🟢"
# elif prediction < HIGH_THR:
#     risk_label = "Moderate Flood Risk"
#     risk_color = "🟠"
# else:
#     risk_label = "High Flood Risk"
#     risk_color = "🔴"


# # ===============================
# # Flood Risk Indicators
# # ===============================
# st.subheader("🔮 Flood Risk Indicators")

# col_left, col_sep, col_right = st.columns([1, 0.05, 1])

# with col_left:
#     st.metric(
#         label="Predicted Flood Probability",
#         value=f"{prediction:.3f}",
#         delta=f"{risk_color} {risk_label}"
#     )
#     st.caption("Values closer to 1 indicate a higher likelihood of flooding.")

# with col_sep:
#     st.markdown(
#         "<div style='height:90px; border-left:1px solid #374151;'></div>",
#         unsafe_allow_html=True
#     )

# with col_right:
#     st.metric(
#         label="Cumulative Risk Score (row_sum)",
#         value=f"{input_data['row_sum']:.1f}"
#     )
#     st.caption("Represents the combined intensity of flood-related risk factors.")

# st.markdown("---")

# # ===============================
# # NEW 1️⃣ Flood Risk Band
# # ===============================
# st.subheader("📍 Flood Risk Context")

# st.markdown(
#     f"""
#     <div style="padding: 1rem; border-radius: 8px; background-color: #0f172a;">
#         <b>Flood Risk Band</b>
#         <div style="display: flex; margin-top: 0.4rem;">
#             <div style="flex:1; height:14px; background:#16a34a;"></div>
#             <div style="flex:1; height:14px; background:#f59e0b;"></div>
#             <div style="flex:1; height:14px; background:#dc2626;"></div>
#         </div>
#         <p style="margin-top: 0.6rem;">
#             Current prediction <b>({prediction:.3f})</b> indicates
#             <b>{risk_label}</b>.
#         </p>
#     </div>
#     """,
#     unsafe_allow_html=True
# )

# # ===============================
# # Threshold awareness (dashboard-calibrated)
# # ===============================
# margin = 0.015  # "near threshold" window

# if prediction < LOW_THR - margin:
#     threshold_note = "🟢 Prediction is comfortably within the low-risk band."
# elif LOW_THR - margin <= prediction < LOW_THR + margin:
#     threshold_note = "⚠️ Prediction is near the low→moderate threshold."
# elif LOW_THR + margin <= prediction < HIGH_THR - margin:
#     threshold_note = "🟠 Prediction is within a stable moderate-risk band."
# elif HIGH_THR - margin <= prediction < HIGH_THR + margin:
#     threshold_note = "⚠️ Prediction is near the moderate→high threshold."
# else:
#     threshold_note = "🔴 Prediction is within the high-risk band."

# st.caption(threshold_note)

# # ===============================
# # NEW 3️⃣ Cumulative Risk Context
# # ===============================
# st.subheader("📈 Cumulative Risk Context")

# st.progress(min(input_data["row_sum"] / 150, 1.0))

# st.caption(
#     f"Cumulative risk score: {input_data['row_sum']:.1f}. "
#     "This value represents the combined magnitude of input risk factors "
#     "and does not directly indicate flood likelihood. "
#     "Flood risk classification is determined by the model’s predicted probability."
# )

# st.markdown("---")

# # ===============================
# # Preparedness Recommendations
# # ===============================
# st.subheader("📚 Preparedness Recommendations")

# if prediction < 0.4:
#     risk_text = "🟢 Low Flood Risk"
#     recommendations = [
#         ("🛠️ Infrastructure Maintenance", "Routine", "🟢"),
#         ("🛣️ Drainage Monitoring", "Normal", "🟢"),
#         ("📢 Community Awareness", "Encourage", "🟢"),
#         ("🚨 Emergency Readiness", "Standby", "🟢"),
#     ]

# elif prediction < 0.6:
#     risk_text = "🟠 Moderate Flood Risk"
#     recommendations = [
#         ("🛠️ Infrastructure Maintenance", "Recommended", "🟠"),
#         ("🛣️ Drainage Performance", "Monitor Closely", "🟠"),
#         ("📢 Community Alerts", "Increase", "🟡"),
#         ("🚨 Emergency Planning", "Prepare", "🟡"),
#     ]

# else:
#     risk_text = "🔴 High Flood Risk"
#     recommendations = [
#         ("🛠️ Infrastructure Inspection", "Urgent", "🔴"),
#         ("🛣️ Drainage Maintenance", "Immediate", "🔴"),
#         ("📢 Public Warnings", "Issue Alerts", "🟠"),
#         ("🚨 Emergency Response", "Activate", "🔴"),
#     ]

# st.markdown(
#     f"""
#     <div style="padding: 1rem 1.25rem;
#                 border-radius: 8px;
#                 background-color: #111827;
#                 border: 1px solid #1f2937;
#                 margin-bottom: 1.2rem;">
#         <h4 style="margin-bottom: 0.6rem;">Risk Level: {risk_text}</h4>
#     """,
#     unsafe_allow_html=True
# )

# for title, status, emoji in recommendations:
#     st.markdown(
#         f"""
#         <div style="display: flex;
#                     justify-content: space-between;
#                     align-items: center;
#                     padding: 0.6rem 0.9rem;
#                     margin-bottom: 0.4rem;
#                     border-radius: 6px;
#                     background-color: #0f172a;
#                     border: 1px solid #1f2937;">
#             <span style="font-size: 1.05rem;">{title}</span>
#             <span style="font-size: 0.95rem;">{emoji} {status}</span>
#         </div>
#         """,
#         unsafe_allow_html=True
#     )

# st.markdown("</div>", unsafe_allow_html=True)
# st.markdown("---")

# # ===============================
# # Explainability section
# # ===============================
# st.subheader("📊 Model Explainability (SHAP)")

# st.write(
#     "The visualisations below explain how individual flood risk factors and "
#     "their cumulative effect influence the model’s prediction."
# )

# col1, col2 = st.columns([1.2, 1])

# with col1:
#     st.image(
#         "figures/shap_summary.png",
#         caption="Global Feature Importance (SHAP Summary)",
#         width=650
#     )

# with col2:
#     st.image(
#         "figures/shap_dependence_row_sum.png",
#         caption="Effect of Cumulative Risk (row_sum)",
#         width=650
#     )

# # ===============================
# # Footer
# # ===============================
# st.markdown(
#     """
#     <hr style="margin-top: 2.5rem; margin-bottom: 1rem;">
#     <div style="text-align: center; font-size: 1.2rem; color: #9ca3af;">
#         Flood Probability Prediction for Community Preparedness |
#         Final Year Project 2025 |
#         SDG 11: Sustainable Cities and Communities <br>
#         Model: CatBoost Regressor | Dataset: Synthetic Flood Risk Data
#     </div>
#     """,
#     unsafe_allow_html=True
# )
#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# # version 5 with claude AI edit finalization (29/12)
# import streamlit as st
# import pandas as pd
# import json
# from catboost import CatBoostRegressor

# # ===============================
# # Page configuration
# # ===============================
# st.set_page_config(
#     page_title="Flood Risk Prediction Dashboard",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # Custom CSS for better aesthetics
# st.markdown("""
#     <style>
#     .main-header {
#         font-size: 3rem;
#         font-weight: 700;
#         background: linear-gradient(120deg, #1e40af 0%, #3b82f6 100%);
#         -webkit-background-clip: text;
#         -webkit-text-fill-color: transparent;
#         margin-bottom: 0.5rem;
#     }
#     .subtitle {
#         font-size: 1.1rem;
#         color: #9ca3af;
#         margin-bottom: 2rem;
#     }
#     .info-box {
#         padding: 1.5rem;
#         border-radius: 12px;
#         background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
#         border: 1px solid #334155;
#         margin-bottom: 2rem;
#         box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
#     }
#     .section-divider {
#         margin: 2.5rem 0;
#         border: none;
#         height: 2px;
#         background: linear-gradient(90deg, transparent, #334155, transparent);
#     }
#     /* Feature 1: Hover effects on cards */
#     .metric-card {
#         transition: transform 0.3s ease, box-shadow 0.3s ease;
#     }
#     .metric-card:hover {
#         transform: translateY(-5px);
#         box-shadow: 0 8px 20px rgba(0,0,0,0.6) !important;
#     }
#     /* Feature 4: Color-coded slider styling */
#     .stSlider > div > div > div > div {
#         background: linear-gradient(to right, #10b981 0%, #f59e0b 50%, #ef4444 100%);
#     }
#     /* Feature 5: Smooth transitions */
#     .metric-value {
#         transition: all 0.5s ease-in-out;
#     }
#     </style>
# """, unsafe_allow_html=True)

# # ===============================
# # Header
# # ===============================
# st.markdown("""
#     <div style="text-align: center; margin-bottom: 2rem;">
#         <h1 style="font-size: 3.5rem; 
#                    font-weight: 800; 
#                    color: #60a5fa; 
#                    margin-bottom: 0.5rem;
#                    text-shadow: 0 2px 10px rgba(96, 165, 250, 0.3);">
#             🌊 Flood Risk Prediction Dashboard
#         </h1>
#         <p style="font-size: 1.1rem; 
#                   color: #9ca3af; 
#                   max-width: 900px; 
#                   margin: 0 auto;">
#             An academic prototype demonstrating ML-driven flood probability assessment for urban planning and community preparedness
#         </p>
#     </div>
# """, unsafe_allow_html=True)

# # ===============================
# # Project Overview
# # ===============================
# with st.expander("📊 **Project & Model Overview**", expanded=False):
#     col1, col2, col3 = st.columns(3)
    
#     with col1:
#         st.markdown("**Dataset**")
#         st.write("Synthetic urban flood risk dataset with 21 predictors covering environmental, infrastructural, and socio-economic factors")
    
#     with col2:
#         st.markdown("**Model**")
#         st.write("CatBoost Regressor with feature engineering (row_sum) and 5-fold cross-validation")
    
#     with col3:
#         st.markdown("**Performance**")
#         st.write("**RMSE:** 0.0186 | **MAE:** 0.0145 | **R²:** 0.867")

# # ===============================
# # Load model and feature metadata
# # ===============================
# @st.cache_resource
# def load_model():
#     model = CatBoostRegressor()
#     model.load_model("models/final_catboost_row_sum.cbm")
#     return model

# @st.cache_data
# def load_feature_columns():
#     with open("artifacts/feature_columns.json", "r") as f:
#         return json.load(f)

# model = load_model()
# feature_columns = load_feature_columns()

# # ===============================
# # Sidebar: Scenario presets
# # ===============================
# st.sidebar.markdown("### 🎛️ Scenario Configuration")

# preset = st.sidebar.selectbox(
#     "Choose a Preset Scenario",
#     [
#         "Custom",
#         "Low Risk Urban Area",
#         "Moderate Risk Scenario",
#         "High Encroachment & Poor Drainage"
#     ],
#     help="Start with a preset or customize your own scenario"
# )

# preset_values = {
#     "Encroachments": 5.0,
#     "MonsoonIntensity": 5.0,
#     "DrainageSystems": 5.0,
#     "DeterioratingInfrastructure": 5.0
# }

# if preset == "Low Risk Urban Area":
#     preset_values = {
#         "Encroachments": 2.0,
#         "MonsoonIntensity": 4.0,
#         "DrainageSystems": 3.0,
#         "DeterioratingInfrastructure": 3.0
#     }
# elif preset == "Moderate Risk Scenario":
#     preset_values = {
#         "Encroachments": 5.0,
#         "MonsoonIntensity": 6.0,
#         "DrainageSystems": 5.0,
#         "DeterioratingInfrastructure": 5.0
#     }
# elif preset == "High Encroachment & Poor Drainage":
#     preset_values = {
#         "Encroachments": 10.0,
#         "MonsoonIntensity": 8.0,
#         "DrainageSystems": 10.0,
#         "DeterioratingInfrastructure": 8.0
#     }

# st.sidebar.markdown("---")
# st.sidebar.markdown("**Adjust Risk Factors:**")

# user_inputs = {}
# for feature in preset_values:
#     user_inputs[feature] = st.sidebar.slider(
#         label=feature.replace("_", " "),
#         min_value=0.0,
#         max_value=10.0,
#         value=preset_values[feature],
#         step=0.5,
#         help=f"Adjust {feature} level (0 = minimal, 10 = severe)"
#     )

# # ===============================
# # Construct model input
# # ===============================
# input_data = {}

# for col in feature_columns:
#     if col in user_inputs:
#         input_data[col] = user_inputs[col]
#     elif col != "row_sum":
#         input_data[col] = 5.0

# input_data["row_sum"] = sum(
#     input_data[col] for col in feature_columns if col != "row_sum"
# )

# X_input = pd.DataFrame([input_data])

# # ===============================
# # Model prediction
# # ===============================
# prediction = model.predict(X_input)[0]

# # ===============================
# # Risk interpretation
# # ===============================
# if prediction < 0.4:
#     risk_label = "Low Flood Risk"
#     risk_color = "#10b981"
#     risk_emoji = "🟢"
#     risk_bg = "background: linear-gradient(135deg, #065f46 0%, #047857 100%);"
# elif prediction < 0.6:
#     risk_label = "Moderate Flood Risk"
#     risk_color = "#f59e0b"
#     risk_emoji = "🟠"
#     risk_bg = "background: linear-gradient(135deg, #92400e 0%, #b45309 100%);"
# else:
#     risk_label = "High Flood Risk"
#     risk_color = "#ef4444"
#     risk_emoji = "🔴"
#     risk_bg = "background: linear-gradient(135deg, #991b1b 0%, #dc2626 100%);"

# # ===============================
# # Prediction Results
# # ===============================
# st.markdown("### 📈 Flood Risk Indicators")

# col1, col2, col3 = st.columns([1, 1, 1])

# with col1:
#     st.markdown(f"""
#         <div class="metric-card" style="{risk_bg} padding: 1.5rem; border-radius: 12px; text-align: center; box-shadow: 0 4px 12px rgba(0,0,0,0.4); height: 200px; display: flex; flex-direction: column; justify-content: center;">
#             <div style="font-size: 0.95rem; color: #d1d5db; margin-bottom: 0.5rem;">Flood Probability</div>
#             <div class="metric-value" style="font-size: 2.5rem; font-weight: 700; color: white;">{prediction:.3f}</div>
#             <div style="font-size: 1.1rem; font-weight: 600; color: white; margin-top: 0.5rem;">{risk_emoji} {risk_label}</div>
#             <div style="font-size: 0.8rem; color: #d1d5db; margin-top: 0.6rem; font-style: italic;">Values closer to 1 indicate a higher likelihood of flooding</div>
#         </div>
#     """, unsafe_allow_html=True)

# with col2:
#     st.markdown(f"""
#         <div class="metric-card" style="background: linear-gradient(135deg, #1e40af 0%, #3b82f6 100%); padding: 1.5rem; border-radius: 12px; text-align: center; box-shadow: 0 4px 12px rgba(59,130,246,0.4); height: 200px; display: flex; flex-direction: column; justify-content: center;">
#             <div style="font-size: 0.95rem; color: #dbeafe; margin-bottom: 0.5rem;">Cumulative Risk Score</div>
#             <div class="metric-value" style="font-size: 2.5rem; font-weight: 700; color: white;">{input_data['row_sum']:.1f}</div>
#             <div style="font-size: 0.8rem; color: #dbeafe; margin-top: 0.6rem; font-style: italic;">Represents the combined intensity of flood-related risk factors</div>
#         </div>
#     """, unsafe_allow_html=True)

# with col3:
#     st.markdown(f"""
#         <div class="metric-card" style="background: linear-gradient(135deg, #334155 0%, #1e293b 100%); padding: 1.5rem; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.4); height: 200px; display: flex; flex-direction: column; justify-content: center;">
#             <div style="font-size: 0.95rem; color: #d1d5db; margin-bottom: 1rem; text-align: center;">Risk Thresholds</div>
#             <div style="font-size: 0.9rem; color: #9ca3af; line-height: 2;">
#                 🟢 Low: < 0.40<br>
#                 🟠 Moderate: 0.40 - 0.60<br>
#                 🔴 High: > 0.60
#             </div>
#         </div>
#     """, unsafe_allow_html=True)

# st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# # ===============================
# # Flood Risk Band
# # ===============================
# st.markdown("### 📍 Flood Risk Context")

# st.markdown(
#     f"""
#     <div style="padding: 1.5rem; 
#                 border-radius: 12px; 
#                 background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
#                 border: 1px solid #334155;
#                 box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);">
#         <div style="font-size: 1.1rem; font-weight: 600; color: #e5e7eb; margin-bottom: 0.8rem;">
#             Flood Risk Band
#         </div>
#         <div style="display: flex; border-radius: 8px; overflow: hidden; margin-top: 0.6rem; height: 18px; box-shadow: 0 2px 4px rgba(0,0,0,0.2);">
#             <div style="flex:1; background: linear-gradient(135deg, #10b981 0%, #059669 100%);"></div>
#             <div style="flex:1; background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);"></div>
#             <div style="flex:1; background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);"></div>
#         </div>
#         <p style="margin-top: 1rem; color: #d1d5db; font-size: 0.95rem;">
#             Current prediction <b style="color: {risk_color};">({prediction:.3f})</b> indicates
#             <b style="color: {risk_color};">{risk_label}</b>.
#         </p>
#     </div>
#     """,
#     unsafe_allow_html=True
# )

# # ===============================
# # Threshold & Risk Band Awareness (FIXED)
# # ===============================
# # Feature 3: Risk trend indicator with arrows
# if prediction < 0.4:
#     threshold_note = "🟢 Prediction lies within a stable low-risk band"
#     threshold_arrow = "→"
#     threshold_color = "#10b981"
# elif 0.4 <= prediction < 0.6:
#     if prediction <= 0.45:
#         threshold_note = "⚠️ Prediction is approaching the moderate-risk threshold"
#         threshold_arrow = "↗️"
#         threshold_color = "#f59e0b"
#     elif prediction >= 0.55:
#         threshold_note = "⚠️ Prediction is approaching the high-risk threshold"
#         threshold_arrow = "↗️"
#         threshold_color = "#ef4444"
#     else:
#         threshold_note = "🟠 Prediction lies within an elevated transitional risk band. Conditions should be monitored"
#         threshold_arrow = "⚠️"
#         threshold_color = "#f59e0b"
# else:
#     threshold_note = "🔴 Prediction lies within a high-risk band requiring immediate attention"
#     threshold_arrow = "⚠️"
#     threshold_color = "#ef4444"

# st.markdown(
#     f"""
#     <div style="margin-top: 1rem; 
#                 padding: 0.75rem 1rem; 
#                 border-radius: 8px; 
#                 background-color: rgba(15, 23, 42, 0.6);
#                 border-left: 4px solid {threshold_color};
#                 color: #d1d5db;
#                 display: flex;
#                 align-items: center;
#                 justify-content: space-between;">
#         <span>{threshold_note}</span>
#         <span style="font-size: 1.5rem;">{threshold_arrow}</span>
#     </div>
#     """,
#     unsafe_allow_html=True
# )

# # ===============================
# # Cumulative Risk Context
# # ===============================
# st.markdown("### 📈 Cumulative Risk Context")

# risk_percentage = min(input_data["row_sum"] / 150, 1.0)

# # Feature 2: Enhanced visualization with gauge-like appearance
# st.markdown(
#     f"""
#     <div style="padding: 1.5rem; 
#                 border-radius: 12px; 
#                 background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
#                 border: 1px solid #334155;
#                 box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);">
#         <div style="position: relative; background-color: #0f172a; 
#                     border-radius: 8px; 
#                     height: 32px; 
#                     overflow: hidden;
#                     box-shadow: inset 0 2px 4px rgba(0,0,0,0.3);">
#             <div style="position: absolute; top: 0; left: 0; right: 0; bottom: 0;
#                         background: linear-gradient(to right, 
#                             #10b981 0%, #10b981 33%, 
#                             #f59e0b 33%, #f59e0b 66%, 
#                             #ef4444 66%, #ef4444 100%);
#                         opacity: 0.2;"></div>
#             <div style="position: relative; background: linear-gradient(90deg, #3b82f6 0%, #2563eb 100%); 
#                         height: 100%; 
#                         width: {risk_percentage * 100}%;
#                         transition: width 0.5s ease-in-out;
#                         box-shadow: 0 0 15px rgba(59, 130, 246, 0.6);
#                         display: flex;
#                         align-items: center;
#                         justify-content: flex-end;
#                         padding-right: 10px;">
#                 <span style="color: white; font-weight: 600; font-size: 0.9rem;">{input_data['row_sum']:.1f}</span>
#             </div>
#         </div>
#         <div style="display: flex; justify-content: space-between; margin-top: 0.5rem; font-size: 0.75rem; color: #6b7280;">
#             <span>0 (Low)</span>
#             <span>75 (Moderate)</span>
#             <span>150 (High)</span>
#         </div>
#         <p style="margin-top: 1rem; color: #9ca3af; font-size: 0.9rem; line-height: 1.6;">
#             Cumulative risk score: <b style="color: #60a5fa;">{input_data['row_sum']:.1f}</b>. 
#             This value represents the combined magnitude of input risk factors 
#             and does not directly indicate flood likelihood. 
#             Flood risk classification is determined by the model's predicted probability.
#         </p>
#     </div>
#     """,
#     unsafe_allow_html=True
# )

# st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# # ===============================
# # Preparedness Recommendations
# # ===============================
# st.markdown("### 📚 Preparedness Recommendations")

# if prediction < 0.4:
#     risk_text = "🟢 Low Flood Risk"
#     recommendations = [
#         ("🛠️ Infrastructure Maintenance", "Routine", "🟢"),
#         ("🛣️ Drainage Monitoring", "Normal", "🟢"),
#         ("📢 Community Awareness", "Encourage", "🟢"),
#         ("🚨 Emergency Readiness", "Standby", "🟢"),
#     ]
#     header_gradient = "background: linear-gradient(135deg, #065f46 0%, #047857 100%);"

# elif prediction < 0.6:
#     risk_text = "🟠 Moderate Flood Risk"
#     recommendations = [
#         ("🛠️ Infrastructure Maintenance", "Recommended", "🟠"),
#         ("🛣️ Drainage Performance", "Monitor Closely", "🟠"),
#         ("📢 Community Alerts", "Increase", "🟡"),
#         ("🚨 Emergency Planning", "Prepare", "🟡"),
#     ]
#     header_gradient = "background: linear-gradient(135deg, #92400e 0%, #b45309 100%);"

# else:
#     risk_text = "🔴 High Flood Risk"
#     recommendations = [
#         ("🛠️ Infrastructure Inspection", "Urgent", "🔴"),
#         ("🛣️ Drainage Maintenance", "Immediate", "🔴"),
#         ("📢 Public Warnings", "Issue Alerts", "🟠"),
#         ("🚨 Emergency Response", "Activate", "🔴"),
#     ]
#     header_gradient = "background: linear-gradient(135deg, #991b1b 0%, #dc2626 100%);"

# st.markdown(
#     f"""
#     <div style="padding: 1.5rem;
#                 border-radius: 12px;
#                 background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
#                 border: 1px solid #334155;
#                 box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);">
#         <div style="{header_gradient}
#                     padding: 1rem;
#                     border-radius: 8px;
#                     margin-bottom: 1rem;
#                     box-shadow: 0 2px 4px rgba(0,0,0,0.3);">
#             <h4 style="margin: 0; color: white; font-size: 1.2rem;">Risk Level: {risk_text}</h4>
#         </div>
#     """,
#     unsafe_allow_html=True
# )

# for title, status, emoji in recommendations:
#     st.markdown(
#         f"""
#         <div style="display: flex;
#                     justify-content: space-between;
#                     align-items: center;
#                     padding: 0.9rem 1.1rem;
#                     margin-bottom: 0.6rem;
#                     border-radius: 8px;
#                     background: linear-gradient(135deg, #0f172a 0%, #020617 100%);
#                     border: 1px solid #1e293b;
#                     box-shadow: 0 2px 4px rgba(0,0,0,0.2);
#                     transition: transform 0.2s;">
#             <span style="font-size: 1rem; color: #e5e7eb;">{title}</span>
#             <span style="font-size: 0.95rem; color: #d1d5db; font-weight: 600;">{emoji} {status}</span>
#         </div>
#         """,
#         unsafe_allow_html=True
#     )

# st.markdown("</div>", unsafe_allow_html=True)
# st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# # ===============================
# # Explainability section
# # ===============================
# st.markdown("### 🔍 Model Explainability (SHAP)")
# st.write("Understanding how individual factors and their cumulative effect influence flood predictions")

# col1, col2 = st.columns(2, gap="large")

# with col1:
#     st.image(
#         "figures/shap_summary.png",
#         caption="📊 Global Feature Importance (SHAP Summary)",
#         width=650
#     )

# with col2:
#     st.image(
#         "figures/shap_dependence_row_sum.png",
#         caption="📈 Effect of Cumulative Risk (row_sum)",
#         width=650
#     )

# st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# # ===============================
# # Footer
# # ===============================
# st.markdown("""
#     <div style="text-align: center; 
#                 padding: 2rem; 
#                 background: linear-gradient(135deg, #0f172a 0%, #020617 100%); 
#                 border-radius: 12px; 
#                 margin-top: 2rem;
#                 border: 1px solid #1e293b;
#                 box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);">
#         <div style="font-size: 1.3rem; font-weight: 600; color: #60a5fa; margin-bottom: 0.5rem;">
#             Flood Probability Prediction for Community Preparedness
#         </div>
#         <div style="font-size: 1rem; color: #9ca3af; line-height: 1.8;">
#             Final Year Project 2025 | SDG 11: Sustainable Cities and Communities<br>
#             Model: CatBoost Regressor | Dataset: Synthetic Flood Risk Data
#         </div>
#     </div>
# """, unsafe_allow_html=True)

import streamlit as st
import pandas as pd
import json
from catboost import CatBoostRegressor

# ===============================
# Page configuration
# ===============================
st.set_page_config(
    page_title="Flood Risk Prediction Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better aesthetics
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(120deg, #1e40af 0%, #3b82f6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    .subtitle {
        font-size: 1.1rem;
        color: #9ca3af;
        margin-bottom: 2rem;
    }
    .info-box {
        padding: 1.5rem;
        border-radius: 12px;
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
        border: 1px solid #334155;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
    }
    .section-divider {
        margin: 2.5rem 0;
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #334155, transparent);
    }
    /* Feature 1: Hover effects on cards */
    .metric-card {
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 20px rgba(0,0,0,0.6) !important;
    }
    /* Feature 4: Color-coded slider styling */
    .stSlider > div > div > div > div {
        background: linear-gradient(to right, #10b981 0%, #f59e0b 50%, #ef4444 100%);
    }
    /* Feature 5: Smooth transitions */
    .metric-value {
        transition: all 0.5s ease-in-out;
    }
    </style>
""", unsafe_allow_html=True)

# ===============================
# Header
# ===============================
st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <h1 style="font-size: 3.5rem; 
                   font-weight: 800; 
                   color: #60a5fa; 
                   margin-bottom: 0.5rem;
                   text-shadow: 0 2px 10px rgba(96, 165, 250, 0.3);">
            🌊 Flood Risk Prediction Dashboard
        </h1>
        <p style="font-size: 1.1rem; 
                  color: #9ca3af; 
                  max-width: 900px; 
                  margin: 0 auto;">
            An academic prototype demonstrating ML-driven flood probability assessment for urban planning and community preparedness
        </p>
    </div>
""", unsafe_allow_html=True)

# ===============================
# Project Overview
# ===============================
with st.expander("📊 **Project & Model Overview**", expanded=False):
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**Dataset**")
        st.write("Synthetic urban flood risk dataset with 21 predictors covering environmental, infrastructural, and socio-economic factors")
    
    with col2:
        st.markdown("**Model**")
        st.write("CatBoost Regressor with feature engineering (row_sum) and 5-fold cross-validation")
    
    with col3:
        st.markdown("**Performance**")
        st.write("**RMSE:** 0.0186 | **MAE:** 0.0145 | **R²:** 0.867")

# ===============================
# Load model and feature metadata
# ===============================
@st.cache_resource
def load_model():
    model = CatBoostRegressor()
    model.load_model("models/final_catboost_row_sum.cbm")
    return model

@st.cache_data
def load_feature_columns():
    with open("artifacts/feature_columns.json", "r") as f:
        return json.load(f)

model = load_model()
feature_columns = load_feature_columns()

# ===============================
# Sidebar: Scenario presets
# ===============================
st.sidebar.markdown("### 🎛️ Scenario Configuration")

preset = st.sidebar.selectbox(
    "Choose a Preset Scenario",
    [
        "Custom",
        "Low Risk Urban Area",
        "Moderate Risk Scenario",
        "High Encroachment & Poor Drainage"
    ],
    help="Start with a preset or customize your own scenario"
)

preset_values = {
    "Encroachments": 5.0,
    "MonsoonIntensity": 5.0,
    "DrainageSystems": 5.0,
    "DeterioratingInfrastructure": 5.0
}

if preset == "Low Risk Urban Area":
    preset_values = {
        "Encroachments": 2.0,
        "MonsoonIntensity": 4.0,
        "DrainageSystems": 3.0,
        "DeterioratingInfrastructure": 3.0
    }
elif preset == "Moderate Risk Scenario":
    preset_values = {
        "Encroachments": 5.0,
        "MonsoonIntensity": 6.0,
        "DrainageSystems": 5.0,
        "DeterioratingInfrastructure": 5.0
    }
elif preset == "High Encroachment & Poor Drainage":
    preset_values = {
        "Encroachments": 10.0,
        "MonsoonIntensity": 8.0,
        "DrainageSystems": 10.0,
        "DeterioratingInfrastructure": 8.0
    }

st.sidebar.markdown("---")
st.sidebar.markdown("**Adjust Risk Factors:**")

user_inputs = {}
for feature in preset_values:
    user_inputs[feature] = st.sidebar.slider(
        label=feature.replace("_", " "),
        min_value=0.0,
        max_value=10.0,
        value=preset_values[feature],
        step=0.5,
        help=f"Adjust {feature} level (0 = minimal, 10 = severe)"
    )

# ===============================
# Construct model input
# ===============================
input_data = {}

for col in feature_columns:
    if col in user_inputs:
        input_data[col] = user_inputs[col]
    elif col != "row_sum":
        input_data[col] = 5.0

input_data["row_sum"] = sum(
    input_data[col] for col in feature_columns if col != "row_sum"
)

X_input = pd.DataFrame([input_data])

# ===============================
# Model prediction
# ===============================
prediction = model.predict(X_input)[0]

# ===============================
# Risk interpretation (dashboard-calibrated)
# ===============================
LOW_THR = 0.48
HIGH_THR = 0.58
if prediction < LOW_THR:
    risk_label = "Low Flood Risk"
    risk_color = "#10b981"
    risk_emoji = "🟢"
    risk_bg = "background: linear-gradient(135deg, #065f46 0%, #047857 100%);"
elif prediction < HIGH_THR:
    risk_label = "Moderate Flood Risk"
    risk_color = "#f59e0b"
    risk_emoji = "🟠"
    risk_bg = "background: linear-gradient(135deg, #92400e 0%, #b45309 100%);"
else:
    risk_label = "High Flood Risk"
    risk_color = "#ef4444"
    risk_emoji = "🔴"
    risk_bg = "background: linear-gradient(135deg, #991b1b 0%, #dc2626 100%);"

# ===============================
# Prediction Results
# ===============================
st.markdown("### 📈 Flood Risk Indicators")

col1, col2, col3 = st.columns([1, 1, 1])

with col1:
    st.markdown(f"""
        <div class="metric-card" style="{risk_bg} padding: 1.5rem; border-radius: 12px; text-align: center; box-shadow: 0 4px 12px rgba(0,0,0,0.4); height: 200px; display: flex; flex-direction: column; justify-content: center;">
            <div style="font-size: 0.95rem; color: #d1d5db; margin-bottom: 0.5rem;">Flood Probability</div>
            <div class="metric-value" style="font-size: 2.5rem; font-weight: 700; color: white;">{prediction:.3f}</div>
            <div style="font-size: 1.1rem; font-weight: 600; color: white; margin-top: 0.5rem;">{risk_emoji} {risk_label}</div>
            <div style="font-size: 0.8rem; color: #d1d5db; margin-top: 0.6rem; font-style: italic;">Values closer to 1 indicate a higher likelihood of flooding</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="metric-card" style="background: linear-gradient(135deg, #1e40af 0%, #3b82f6 100%); padding: 1.5rem; border-radius: 12px; text-align: center; box-shadow: 0 4px 12px rgba(59,130,246,0.4); height: 200px; display: flex; flex-direction: column; justify-content: center;">
            <div style="font-size: 0.95rem; color: #dbeafe; margin-bottom: 0.5rem;">Cumulative Risk Score</div>
            <div class="metric-value" style="font-size: 2.5rem; font-weight: 700; color: white;">{input_data['row_sum']:.1f}</div>
            <div style="font-size: 0.8rem; color: #dbeafe; margin-top: 0.6rem; font-style: italic;">Represents the combined intensity of flood-related risk factors</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
        <div class="metric-card" style="background: linear-gradient(135deg, #334155 0%, #1e293b 100%); padding: 1.5rem; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.4); height: 200px; display: flex; flex-direction: column; justify-content: center;">
            <div style="font-size: 0.95rem; color: #d1d5db; margin-bottom: 1rem; text-align: center;">Risk Thresholds</div>
            <div style="font-size: 0.9rem; color: #9ca3af; line-height: 2;">
                🟢 Low: < 0.48<br>
                🟠 Moderate: 0.48 - 0.58<br>
                🔴 High: > 0.58
            </div>
        </div>
    """, unsafe_allow_html=True)

st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# ===============================
# Flood Risk Band
# ===============================
st.markdown("### 📍 Flood Risk Context")

st.markdown(
    f"""
    <div style="padding: 1.5rem; 
                border-radius: 12px; 
                background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
                border: 1px solid #334155;
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);">
        <div style="font-size: 1.1rem; font-weight: 600; color: #e5e7eb; margin-bottom: 0.8rem;">
            Flood Risk Band
        </div>
        <div style="display: flex; border-radius: 8px; overflow: hidden; margin-top: 0.6rem; height: 18px; box-shadow: 0 2px 4px rgba(0,0,0,0.2);">
            <div style="flex:1; background: linear-gradient(135deg, #10b981 0%, #059669 100%);"></div>
            <div style="flex:1; background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);"></div>
            <div style="flex:1; background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);"></div>
        </div>
        <p style="margin-top: 1rem; color: #d1d5db; font-size: 0.95rem;">
            Current prediction <b style="color: {risk_color};">({prediction:.3f})</b> indicates
            <b style="color: {risk_color};">{risk_label}</b>.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

# ===============================
# Threshold awareness (dashboard-calibrated)
# ===============================
# Feature 3: Risk trend indicator with arrows
margin = 0.015  # "near threshold" window
if prediction < LOW_THR - margin:
    threshold_note = "🟢 Prediction is comfortably within the low-risk band"
    threshold_arrow = "→"
    threshold_color = "#10b981"
elif LOW_THR - margin <= prediction < LOW_THR + margin:
    threshold_note = "⚠️ Prediction is near the low→moderate threshold"
    threshold_arrow = "↗️"
    threshold_color = "#f59e0b"
elif LOW_THR + margin <= prediction < HIGH_THR - margin:
    threshold_note = "🟠 Prediction is within a stable moderate-risk band"
    threshold_arrow = "→"
    threshold_color = "#f59e0b"
elif HIGH_THR - margin <= prediction < HIGH_THR + margin:
    threshold_note = "⚠️ Prediction is near the moderate→high threshold"
    threshold_arrow = "↗️"
    threshold_color = "#ef4444"
else:
    threshold_note = "🔴 Prediction is within the high-risk band"
    threshold_arrow = "⚠️"
    threshold_color = "#ef4444"

st.markdown(
    f"""
    <div style="margin-top: 1rem; 
                padding: 0.75rem 1rem; 
                border-radius: 8px; 
                background-color: rgba(15, 23, 42, 0.6);
                border-left: 4px solid {threshold_color};
                color: #d1d5db;
                display: flex;
                align-items: center;
                justify-content: space-between;">
        <span>{threshold_note}</span>
        <span style="font-size: 1.5rem;">{threshold_arrow}</span>
    </div>
    """,
    unsafe_allow_html=True
)

# ===============================
# Cumulative Risk Context
# ===============================
st.markdown("### 📈 Cumulative Risk Context")

risk_percentage = min(input_data["row_sum"] / 150, 1.0)

# Feature 2: Enhanced visualization with gauge-like appearance
st.markdown(
    f"""
    <div style="padding: 1.5rem; 
                border-radius: 12px; 
                background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
                border: 1px solid #334155;
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);">
        <div style="position: relative; background-color: #0f172a; 
                    border-radius: 8px; 
                    height: 32px; 
                    overflow: hidden;
                    box-shadow: inset 0 2px 4px rgba(0,0,0,0.3);">
            <div style="position: absolute; top: 0; left: 0; right: 0; bottom: 0;
                        background: linear-gradient(to right, 
                            #10b981 0%, #10b981 33%, 
                            #f59e0b 33%, #f59e0b 66%, 
                            #ef4444 66%, #ef4444 100%);
                        opacity: 0.2;"></div>
            <div style="position: relative; background: linear-gradient(90deg, #3b82f6 0%, #2563eb 100%); 
                        height: 100%; 
                        width: {risk_percentage * 100}%;
                        transition: width 0.5s ease-in-out;
                        box-shadow: 0 0 15px rgba(59, 130, 246, 0.6);
                        display: flex;
                        align-items: center;
                        justify-content: flex-end;
                        padding-right: 10px;">
                <span style="color: white; font-weight: 600; font-size: 0.9rem;">{input_data['row_sum']:.1f}</span>
            </div>
        </div>
        <div style="display: flex; justify-content: space-between; margin-top: 0.5rem; font-size: 0.75rem; color: #6b7280;">
            <span>0 (Low)</span>
            <span>75 (Moderate)</span>
            <span>150 (High)</span>
        </div>
        <p style="margin-top: 1rem; color: #9ca3af; font-size: 0.9rem; line-height: 1.6;">
            Cumulative risk score: <b style="color: #60a5fa;">{input_data['row_sum']:.1f}</b>. 
            This value represents the combined magnitude of input risk factors 
            and does not directly indicate flood likelihood. 
            Flood risk classification is determined by the model's predicted probability.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# ===============================
# Preparedness Recommendations
# ===============================
st.markdown("### 📚 Preparedness Recommendations")

if prediction < LOW_THR:
    risk_text = "🟢 Low Flood Risk"
    recommendations = [
        ("🛠️ Infrastructure Maintenance", "Routine", "🟢"),
        ("🛣️ Drainage Monitoring", "Normal", "🟢"),
        ("📢 Community Awareness", "Encourage", "🟢"),
        ("🚨 Emergency Readiness", "Standby", "🟢"),
    ]
    header_gradient = "background: linear-gradient(135deg, #065f46 0%, #047857 100%);"

elif prediction < HIGH_THR:
    risk_text = "🟠 Moderate Flood Risk"
    recommendations = [
        ("🛠️ Infrastructure Maintenance", "Recommended", "🟠"),
        ("🛣️ Drainage Performance", "Monitor Closely", "🟠"),
        ("📢 Community Alerts", "Increase", "🟡"),
        ("🚨 Emergency Planning", "Prepare", "🟡"),
    ]
    header_gradient = "background: linear-gradient(135deg, #92400e 0%, #b45309 100%);"

else:
    risk_text = "🔴 High Flood Risk"
    recommendations = [
        ("🛠️ Infrastructure Inspection", "Urgent", "🔴"),
        ("🛣️ Drainage Maintenance", "Immediate", "🔴"),
        ("📢 Public Warnings", "Issue Alerts", "🟠"),
        ("🚨 Emergency Response", "Activate", "🔴"),
    ]
    header_gradient = "background: linear-gradient(135deg, #991b1b 0%, #dc2626 100%);"

st.markdown(
    f"""
    <div style="padding: 1.5rem;
                border-radius: 12px;
                background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
                border: 1px solid #334155;
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);">
        <div style="{header_gradient}
                    padding: 1rem;
                    border-radius: 8px;
                    margin-bottom: 1rem;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.3);">
            <h4 style="margin: 0; color: white; font-size: 1.2rem;">Risk Level: {risk_text}</h4>
        </div>
    """,
    unsafe_allow_html=True
)

for title, status, emoji in recommendations:
    st.markdown(
        f"""
        <div style="display: flex;
                    justify-content: space-between;
                    align-items: center;
                    padding: 0.9rem 1.1rem;
                    margin-bottom: 0.6rem;
                    border-radius: 8px;
                    background: linear-gradient(135deg, #0f172a 0%, #020617 100%);
                    border: 1px solid #1e293b;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.2);
                    transition: transform 0.2s;">
            <span style="font-size: 1rem; color: #e5e7eb;">{title}</span>
            <span style="font-size: 0.95rem; color: #d1d5db; font-weight: 600;">{emoji} {status}</span>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("</div>", unsafe_allow_html=True)
st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# ===============================
# Explainability section
# ===============================
st.markdown("### 🔍 Model Explainability (SHAP)")
st.write("Understanding how individual factors and their cumulative effect influence flood predictions")

col1, col2 = st.columns(2, gap="large")

with col1:
    st.image(
        "figures/shap_summary.png",
        caption="📊 Global Feature Importance (SHAP Summary)",
        width=650
    )

with col2:
    st.image(
        "figures/shap_dependence_row_sum.png",
        caption="📈 Effect of Cumulative Risk (row_sum)",
        width=650
    )

st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# ===============================
# Footer
# ===============================
st.markdown("""
    <div style="text-align: center; 
                padding: 2rem; 
                background: linear-gradient(135deg, #0f172a 0%, #020617 100%); 
                border-radius: 12px; 
                margin-top: 2rem;
                border: 1px solid #1e293b;
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);">
        <div style="font-size: 1.3rem; font-weight: 600; color: #60a5fa; margin-bottom: 0.5rem;">
            Flood Probability Prediction for Community Preparedness
        </div>
        <div style="font-size: 1rem; color: #9ca3af; line-height: 1.8;">
            Final Year Project 2025 | SDG 11: Sustainable Cities and Communities<br>
            Model: CatBoost Regressor | Dataset: Synthetic Flood Risk Data
        </div>
    </div>
""", unsafe_allow_html=True)