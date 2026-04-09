# Use official Python image
FROM python:3.14-slim

# Set working directory
WORKDIR /app

# Copy v2 app.py
COPY app.py .

# Install Flask
RUN pip install --no-cache-dir Flask

# Expose port 5050
EXPOSE 5050

# Run the app
CMD ["python", "app.py"]