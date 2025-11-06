run:
	uvicorn app.main:app --reload

run-prod:
	uvicorn app.main:app --host 0.0.0.0 --port 8000

install:
	pip install -r requirements.txt

test:
	pytest

freeze:
	pip freeze > requirements.txt
