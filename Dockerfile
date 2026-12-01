FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && useradd --create-home appuser && mkdir /data && chown appuser /data
COPY app.py .
USER appuser
ENV DATABASE_PATH=/data/tickets.db APP_ENV=PROD
EXPOSE 8000
CMD ["waitress-serve", "--host=0.0.0.0", "--port=8000", "app:app"]
