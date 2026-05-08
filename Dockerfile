FROM python:3.10-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY backend/requirements.txt backend-reqs.txt
COPY frontend/requirements.txt frontend-reqs.txt

RUN pip install --no-cache-dir -r backend-reqs.txt
RUN pip install --no-cache-dir -r frontend-reqs.txt

COPY . .

EXPOSE 8000
EXPOSE 8501
