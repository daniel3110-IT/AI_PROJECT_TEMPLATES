# Makefile — {{PROJECT_NAME}} (software engineering)
# Common build/run/test targets. Replace {{…}} as needed.

.PHONY: help install lint test up down logs clean

help:
	@echo "Targets: install lint test up down logs clean"

install:
	@echo "Install dependencies for {{PROJECT_NAME}}"

lint:
	@echo "Run linters / syntax checks"
	# e.g. php -l $$file ; python3 -m py_compile ; flake8 ; ruff check

test:
	@echo "Run test suite"
	# e.g. python3 -m unittest discover -s tests

up:
	docker compose up -d --build

down:
	docker compose down

logs:
	docker compose logs -f --tail=100

clean:
	docker compose down -v
