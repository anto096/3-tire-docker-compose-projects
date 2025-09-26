FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt requirements.txt
COPY app_tier.py app_tier.py
RUN pip install --no-cache-dir -r requirements.txt
EXPOSE 5000
CMD ["python", "app_tier.py"]
