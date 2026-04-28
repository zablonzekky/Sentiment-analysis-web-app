.PHONY: install run test lint

install:
	pip install -r requirements/dev.txt

run:
	python manage.py runserver

test:
	pytest

lint:
	ruff check .
