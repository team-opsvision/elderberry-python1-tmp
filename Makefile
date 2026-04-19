APP_NAME := $(shell jq -r .name lab-config.json)
APP_PORT := $(shell jq -r .localPort lab-config.json)

.PHONY: up down restart logs ps build test scan shell clean

up:
	docker compose up --build -d
	@echo ""
	@echo "→ $(APP_NAME) running at http://localhost:$(APP_PORT)"
	@echo "  health: http://localhost:$(APP_PORT)/health"
	@echo "  info:   http://localhost:$(APP_PORT)/info"

down:
	docker compose down

restart: down up

logs:
	docker compose logs -f

ps:
	docker compose ps

build:
	docker build -t $(APP_NAME) .

test:
	docker compose run --rm app pytest -v

scan:
	@test -n "$$IQ_SERVER_URL" || (echo "Set IQ_SERVER_URL" && exit 1)
	@test -n "$$IQ_USERNAME"   || (echo "Set IQ_USERNAME"   && exit 1)
	@test -n "$$IQ_TOKEN"      || (echo "Set IQ_TOKEN"      && exit 1)
	nexus-iq-cli \
	    --server-url="$$IQ_SERVER_URL" \
	    --authentication="$$IQ_USERNAME:$$IQ_TOKEN" \
	    --application-id="$(APP_NAME)" \
	    --stage=develop \
	    .

shell:
	docker compose exec app sh

clean:
	docker compose down -v --remove-orphans
	docker image prune -f
