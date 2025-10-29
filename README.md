# Crop Yield Prediction MLOps Project

This project implements a machine learning pipeline for predicting crop yields using MLflow, Databricks, and Streamlit.

## Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/kaustubh-karnik-2027/machine-learning.git
   cd machine-learning
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   
   Create a `.env` file (copy from `.env.example`):
   ```bash
   cp .env.example .env
   ```
   
   Then edit `.env` and add your Databricks credentials:
   ```
   DATABRICKS_HOST=https://dbc-0012184d-a4c4.cloud.databricks.com
   DATABRICKS_TOKEN=your_actual_token_here
   ```

4. **Download the model**
   
   Set environment variables and run:
   ```bash
   # On Windows PowerShell
   $env:DATABRICKS_TOKEN="your_token_here"
   python download_model.py
   
   # On Linux/Mac
   export DATABRICKS_TOKEN="your_token_here"
   python download_model.py
   ```

5. **Run the Streamlit app**
   ```bash
   streamlit run app.py
   ```

## Docker Deployment

Build and run using Docker:
```bash
docker build -t crop-yield-streamlit .
docker run --rm -p 8501:8501 crop-yield-streamlit
```

## Project Structure

- `app.py` - Streamlit frontend application
- `download_model.py` - Script to download model from Databricks
- `requirements.txt` - Python dependencies
- `Dockerfile` - Docker configuration
- `model_artifacts/` - Downloaded MLflow model artifacts
- `yield_df.csv` - Sample crop yield data

## Security Note

⚠️ **Never commit your `.env` file or expose your Databricks token!** The `.env` file is excluded via `.gitignore`.
