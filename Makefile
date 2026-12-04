.PHONY: run test api
run:
	PYTHONPATH=src python -m voiceguard.main --input data/sample_calls.json --output audit_report.json
test:
	PYTHONPATH=src pytest -q
api:
	PYTHONPATH=src uvicorn voiceguard.api:app --host 0.0.0.0 --port 8000
