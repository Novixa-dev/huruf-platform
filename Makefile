# Huruf root Makefile: one entry point for services, tests, lint and docs checks.
SHELL := /bin/bash
.DEFAULT_GOAL := help
PY ?= python3

.PHONY: help up down ps logs tools-install tools-test tools-lint check-docs api-test web-test test lint

help: ## List targets
	@grep -E '^[a-zA-Z0-9_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-14s %s\n", $$1, $$2}'

up: ## Start local services (postgres, redis, meilisearch, mailpit, rustfs)
	docker compose up -d

down: ## Stop local services (volumes are kept)
	docker compose down

ps: ## Service status
	docker compose ps

logs: ## Follow service logs
	docker compose logs -f --tail=100

tools-install: ## Install huruf_tools (editable) with dev extras
	$(PY) -m pip install -e "tools/huruf_tools[dev]"

tools-test: ## Python tools tests
	$(PY) -m pytest tools/huruf_tools -q

tools-lint: ## Ruff lint and format check for tools/ and scripts/
	ruff check tools scripts
	ruff format --check tools scripts

check-docs: ## Docs links, ID uniqueness and cross-references
	$(PY) scripts/check_docs.py

api-test: ## Laravel tests (after S00-T05)
	@if [ -f apps/api/artisan ]; then cd apps/api && php artisan test; else echo "apps/api not scaffolded yet (S00-T05)"; fi

web-test: ## Next.js tests (after S00-T06)
	@if [ -f apps/web/package.json ]; then cd apps/web && pnpm test; else echo "apps/web not scaffolded yet (S00-T06)"; fi

test: tools-test api-test web-test ## All test suites

lint: tools-lint ## All linters
	@if [ -f apps/api/artisan ]; then cd apps/api && ./vendor/bin/pint --test && ./vendor/bin/phpstan analyse; fi
	@if [ -f apps/web/package.json ]; then cd apps/web && pnpm lint && pnpm typecheck; fi
