SHELL := /bin/bash

.PHONY: setup generate-data mcp ui test benchmark clean

setup:
	python -m venv venv
	source venv/bin/activate && pip install -e .

generate-data:
	python data/generate_dataset.py

mcp:
	mcp dev src/mcp_server.py

ui:
	streamlit run ui/app.py

test:
	pytest tests/test_veritas.py

benchmark:
	python benchmarks/run_ablation.py

clean:
	rm -rf venv data/*.pdf data/ground_truth.json data/audit_traces.db
