# Use an official, lightweight Python base image
FROM python:3.11-slim

# Set system environment variables to optimize Python performance inside Docker
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set the working directory inside the container
WORKDIR /app

# Install system dependencies required for compiling certain Python database drivers (e.g., psycopg2)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy your requirements.txt file into the container image cache layer
COPY requirements.txt .

# Upgrade pip and install all Python big data management libraries
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy the rest of your local assignment files into the container working directory
COPY . .

# Set a default command to keep the container open as an interactive workspace shell environment
CMD ["bash"]