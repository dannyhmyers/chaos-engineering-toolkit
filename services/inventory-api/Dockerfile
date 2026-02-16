FROM python:3.12-alpine
WORKDIR /app

RUN apk add --no-cache curl bash
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY src ./src
EXPOSE 8081
CMD ["sh","-lc","opentelemetry-instrument python -m src.app"]
