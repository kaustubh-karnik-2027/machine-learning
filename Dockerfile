# --- Stage 1: The "Builder" ---
FROM python:3.10 as builder

WORKDIR /builder
COPY requirements.txt .

# Install dependencies into a temporary location
RUN pip install --no-cache-dir --target=/builder/packages -r requirements.txt

# --- Stage 2: The "Final" Image ---
FROM python:3.10-slim

WORKDIR /app

# Copy the installed libraries
COPY --from=builder /builder/packages /usr/local/lib/python3.10/site-packages/

# *** THIS IS THE CRITICAL FIX ***
# Copy the executables (like 'streamlit') into the final image's PATH
COPY --from=builder /builder/packages/bin /usr/local/bin/

# Copy your app and model
COPY ./model_artifacts ./model_artifacts
COPY app.py .

# Expose the port
EXPOSE 8501

# Run the app
CMD ["streamlit", "run", "app.py", "--server.port", "8501", "--server.address", "0.0.0.0"]