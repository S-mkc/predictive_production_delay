# Simple simulation Dockerfile for Predictive Production Delay app
FROM python:3.11-slim

WORKDIR /opt/predictive_production_delay

COPY predictive_production_delay/ ./predictive_production_delay/
COPY requirements.txt ./requirements.txt

RUN apt-get update && apt-get install -y build-essential \
    && pip install --no-cache-dir -r requirements.txt \
    && apt-get remove -y build-essential && apt-get autoremove -y

EXPOSE 8000

CMD ["bash", "-c", "echo 'Predictive Production Delay app ready inside container.' && ls -la /opt/predictive_production_delay/predictive_production_delay"]