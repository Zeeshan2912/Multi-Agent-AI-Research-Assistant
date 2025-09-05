.PHONY: setup run test docker-up docker-down

setup:
	python -m venv .venv
	. .venv/bin/activate && pip install -r requirements.txt

run:
	uvicorn backend.app:app --reload & streamlit run frontend/streamlit_app.py

test:
	pytest -q

docker-up:
	docker compose up --build

docker-down:
	docker compose down
