.PHONY: install lint format test run docker-build docker-run

install:
	pip install -r requirements.txt

format:
	black src/ tests/

lint:
	black --check src/ tests/
	pylint src/

test:
	pytest tests/ --cov=src --cov-report=term-missing --cov-fail-under=70

run:
	uvicorn api.api:app --reload --port 8000

docker-build:
	docker build -t summarizer-api .

docker-run:
	docker run -p 8000:8000 summarizer-api