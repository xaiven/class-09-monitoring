FROM python:3.10-slim

WORKDIR /app
COPY . /app

RUN pip install -r requirements.txt
RUN pip install prometheus_client

CMD ["python", "main.py"]
