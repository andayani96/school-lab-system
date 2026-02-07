# 1. Base image Python
FROM python:3.10-slim

# 2. Set working directory di dalam container
WORKDIR /app

# 3. Copy requirements dan install dependency
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy semua file project ke container
COPY . .

# 5. Expose port Flask
EXPOSE 5000

# 6. Jalankan aplikasi
CMD ["python", "app.py"]
