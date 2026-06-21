# Use an official Python runtime built on a light Linux distribution
FROM python:3.12-slim

# Install system libraries required by Tkinter and modern graphics rendering
RUN apt-get update && apt-get install -y \
    python3-tk \
    tk-dev \
    libgl1 \
    libglx-mesa0 \
    libx11-6 \
    && rm -rf /var/lib/apt/lists/*

# Set the working workspace directory
WORKDIR /app

# Copy dependency structures and install Python packages
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all the modules, datasets, and app.py inside the image container
COPY . .

# Default trigger point to run the application suite dashboard
CMD ["python", "app.py"]