FROM python:3.12-slim
WORKDIR /app
USER root
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
EXPOSE 8000
USER 1001
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app:app"]