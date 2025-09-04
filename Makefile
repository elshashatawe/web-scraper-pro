install:
	python -m venv .venv && . .venv/Scripts/activate || . .venv/bin/activate; \
	pip install -U pip; pip install -r requirements.txt; pre-commit install

lint:
	pre-commit run --all-files

test:
	pytest -q

run:
	python -m web_scraper.cli --config configs/config.yaml
