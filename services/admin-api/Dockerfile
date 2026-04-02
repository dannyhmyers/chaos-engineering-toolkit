FROM python:3.11-alpine

RUN apk add --no-cache \
    bash \
    curl \
    docker-cli \
    docker-cli-compose

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src ./src

EXPOSE 8095

CMD ["python", "-m", "src.app"]