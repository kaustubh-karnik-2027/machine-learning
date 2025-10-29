import mlflow
import os
import shutil

# --- Config ---
# Load credentials from environment variables (secure approach)
DATABRICKS_HOST = os.getenv("DATABRICKS_HOST", "https://dbc-0012184d-a4c4.cloud.databricks.com")
DATABRICKS_TOKEN = os.getenv("DATABRICKS_TOKEN")

if not DATABRICKS_TOKEN:
    raise ValueError("❌ DATABRICKS_TOKEN environment variable is not set!")

# *** THIS IS THE FIX: Use the full 3-level UC name ***
MODEL_NAME = "workspace.default.xgb_crop_yield_model"

MODEL_VERSION = 2
OUTPUT_PATH = "./model_artifacts"
# --------------

# Set environment variables for MLflow to use
os.environ["DATABRICKS_HOST"] = DATABRICKS_HOST
os.environ["DATABRICKS_TOKEN"] = DATABRICKS_TOKEN

print(f"📦 Attempting to download model '{MODEL_NAME}' version '{MODEL_VERSION}'...")
print(f"Using host: {DATABRICKS_HOST}")

# 1. Set the MLflow tracking URI to 'databricks'
mlflow.set_tracking_uri("databricks")

# 2. Define the model URI
model_uri = f"models:/{MODEL_NAME}/{MODEL_VERSION}"

# 3. Clean up old artifacts
if os.path.exists(OUTPUT_PATH):
    print(f"Removing old directory: {OUTPUT_PATH}")
    shutil.rmtree(OUTPUT_PATH)

# 4. Download the model artifacts
print(f"Downloading model from: {model_uri}")
try:
    mlflow.artifacts.download_artifacts(
        artifact_uri=model_uri,
        dst_path=OUTPUT_PATH
    )
    print(f"✅ Model downloaded successfully to: {OUTPUT_PATH}")
except Exception as e:
    print(f"🔥 Error downloading model: {e}")
    print("Please check your MODEL_NAME, MODEL_VERSION, and auth credentials.")