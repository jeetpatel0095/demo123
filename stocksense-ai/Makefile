.PHONY: up down logs test validate
up:
	docker compose up --build -d
down:
	docker compose down
logs:
	docker compose logs -f odoo
test:
	PYTHONPATH=ml_engine/src python -m unittest discover -s ml_engine/tests -v
validate:
	python scripts/validate_repository.py
