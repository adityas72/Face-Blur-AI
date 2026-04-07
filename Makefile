PYTHON ?= python3

.PHONY: test benchmark api docker-build

test:
	$(PYTHON) -m compileall app core vision processing utils tests runtime_settings.py
	pytest -q

benchmark:
	$(PYTHON) scripts/benchmark_pipeline.py --frames 120 --output-dir reports/local

api:
	uvicorn app.api:app --reload

docker-build:
	docker build -t privacy-protection-ai:latest .
