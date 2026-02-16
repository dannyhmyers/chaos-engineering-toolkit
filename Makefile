.PHONY: preflight build up down logs tracing ps tail stop

preflight:
	./preflight.sh

build:
	docker compose build

up:
	docker compose up -d --build

down:
	docker compose down -v

logs:
	docker compose --profile logs up -d

tracing:
	docker compose --profile tracing up -d

ps:
	docker compose ps

tail:
	docker compose logs -f --tail=100

stop:
	./chaosctl stop

clean-all:
	docker rm -f orders-api inventory-api inventory-proxy prometheus grafana loadgen loki promtail tempo otel-collector 2>/dev/null || true
	docker network prune -f
	docker volume prune -f

gameday-compose:
	./gameday/gameday run --mode compose --scenario gameday/scenarios/gameday-basic.yaml

gameday-kind:
	./gameday/gameday run --mode kind --scenario gameday/scenarios/gameday-basic-k8s.yaml
