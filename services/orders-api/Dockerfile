FROM python:3.12-alpine
WORKDIR /app

RUN apk add --no-cache curl iproute2 iptables bash

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src ./src
EXPOSE 8080

# Auto-instrument Flask + requests when tracing profile is enabled
ENV OTEL_PYTHON_LOGGING_AUTO_INSTRUMENTATION_ENABLED=false

CMD ["sh","-lc","opentelemetry-instrument python -m src.app"]
