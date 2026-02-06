FROM python:3.11-slim

WORKDIR /app

COPY app/ app/
COPY config/ config/

RUN pip install flask boto3

CMD ["python", "app/main.py"]