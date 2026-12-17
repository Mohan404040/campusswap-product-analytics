.PHONY: setup run test notebooks all
setup:
	pip install -r requirements-dev.txt
run:
	python scripts/run_analysis.py
test:
	pytest -q
notebooks:
	jupyter nbconvert --to notebook --execute --inplace notebooks/*.ipynb
all: run test
