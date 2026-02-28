# Use official Python 3.11 image
FROM python:3.11.9-slim

# Set working directory
WORKDIR /app

# Copy your app code
COPY . /app

# Upgrade pip and install dependencies
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# Expose port for Render
ENV PORT=10000

# Start command
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "10000"]