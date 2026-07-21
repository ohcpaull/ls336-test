FROM python:3.12-slim

WORKDIR /app

COPY secop_to_mqtt.py .

RUN pip install paho-mqtt frappy-core

CMD ["python", "secop_to_mqtt.py"]
