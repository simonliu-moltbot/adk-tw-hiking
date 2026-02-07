.PHONY: build run dev

build:
	docker build -t adk-tw-hiking .

run:
	docker run -it -p 8000:8000 --env-file .env adk-tw-hiking

dev:
	adk web . --reload_agents
