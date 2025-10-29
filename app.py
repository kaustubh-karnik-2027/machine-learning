import streamlit as st
import pandas as pd
import mlflow # 👈 ADDED: To load the model
import os

# -------------------------------
# 🔧 CONFIGURATION
# -------------------------------
MODEL_PATH = "./model_artifacts"
# 🚫 REMOVED: DATABRICKS_URL and DATABRICKS_TOKEN (no longer needed!)

# -------------------------------
# 🚀 MODEL LOADING
# -------------------------------
# Use Streamlit's cache to load the model only once
@st.cache_resource
def load_model():
    print(f"Loading model from: {MODEL_PATH}")
    if not os.path.exists(MODEL_PATH):
        st.error(f"Model directory not found: {MODEL_PATH}")
        return None
    try:
        model = mlflow.pyfunc.load_model(MODEL_PATH)
        print("✅ Model loaded successfully!")
        return model
    except Exception as e:
        st.error(f"🔥 Error loading model: {e}")
        return None

# Load the model on script startup
model = load_model()

# -------------------------------
# 🎨 STREAMLIT APP UI
# -------------------------------
st.set_page_config(page_title="🌾 Crop Yield Prediction", layout="centered")
st.title("🌾 Crop Yield Prediction App")
st.caption("Predict crop yield (in hectograms per hectare) using a local model")

st.subheader("📥 Input Parameters")

col1, col2 = st.columns(2)
with col1:
    year = st.number_input("Year", min_value=1900, max_value=2100, value=2010)
    rainfall = st.number_input("Average Rainfall (mm per year)", min_value=0.0, value=600.0)
with col2:
    pesticides = st.number_input("Pesticides Used (tonnes)", min_value=0.0, value=5000.0)
    avg_temp = st.number_input("Average Temperature (°C)", min_value=-10.0, value=25.0)

# -------------------------------
# 🎯 PREDICT FUNCTION (MODIFIED)
# -------------------------------
def predict_yield(year, rainfall, pesticides, avg_temp):
    if model is None:
        st.error("Model is not loaded. Cannot predict.")
        return None

    # Prepare dataframe in the expected schema
    data = {
        "Year": [year],
        "average_rain_fall_mm_per_year": [rainfall],
        "pesticides_tonnes": [pesticides],
        "avg_temp": [avg_temp],
    }
    df = pd.DataFrame(data)

    # --- THIS IS THE NEW LOGIC ---
    try:
        prediction = model.predict(df)
        return prediction[0] # Get the first (and only) prediction
    except Exception as e:
        st.error(f"❌ Prediction Error: {e}")
        return None
    # 🚫 REMOVED: All 'requests' and 'json' logic
    # -----------------------------

# -------------------------------
# 🔮 RUN PREDICTION
# -------------------------------
if st.button("🔮 Predict Crop Yield"):
    if model: # Only run if the model loaded successfully
        with st.spinner("Predicting..."):
            prediction = predict_yield(year, rainfall, pesticides, avg_temp)
            if prediction is not None:
                tons_per_ha = prediction / 10000  # Convert hg/ha → tons/ha
                st.success("✅ Prediction Complete!")
                st.metric("Predicted Yield", f"{prediction:,.2f} hg/ha")
                st.metric("Equivalent Yield", f"{tons_per_ha:,.4f} tons/ha")
    else:
        st.error("Model failed to load. Please check the logs.")

# -------------------------------
# ℹ️ FOOTNOTE
# -------------------------------
st.markdown("""
---
**Units Explanation:**
- **hg/ha (hectograms per hectare)** → standard FAO unit for yield
- **1 hg/ha = 0.1 kg/ha**, **10,000 hg/ha = 1 ton/ha**

_Model loaded locally from model artifacts._
""")