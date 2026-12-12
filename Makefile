.PHONY: install test lint format validate mock-report export-prompts docker

install:
	python3 -m pip install -e ".[dev]"

test:
	ruff check src tests scripts
	ruff format --check src tests scripts
	pytest

lint:
	ruff check src tests scripts
	ruff format --check src tests scripts

format:
	ruff check --fix src tests scripts
	ruff format src tests scripts

validate:
	srb validate

mock-report:
	srb run --model mock --suite all --output results/mock.jsonl
	srb report --input results/mock.jsonl --output reports/mock

export-prompts:
	srb export-prompts --output runs/prompts.jsonl --seed 20261203

docker:
	docker build -t srb .
	docker run --rm srb validate
