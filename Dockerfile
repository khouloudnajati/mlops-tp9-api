FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .
COPY models/ models/

EXPOSE 8443

CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8443", "--ssl-keyfile", "certs/key.pem", "--ssl-certfile", "certs/cert.pem"]