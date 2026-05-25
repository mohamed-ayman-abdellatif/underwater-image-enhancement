# Use official lightweight Python image
FROM python:3.9-slim

# Install system dependencies required for OpenCV headless execution
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1-mesa-glx \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy script
COPY enhance.py .

# Set entry point
ENTRYPOINT ["python", "enhance.py"]
