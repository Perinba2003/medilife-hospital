# Use Python 3.12 slim image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy application files
COPY hospital.py .

COPY patient/ ./patient/
COPY admin/ ./admin/
COPY appointment/ ./appointment/
COPY billing/ ./billing/

# Run the application
CMD ["python", "hospital.py"]
