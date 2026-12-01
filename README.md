# CIT225 Lab 5.1 – IT Support Ticket Tracker

Flask and SQLite example prepared with AI assistance. Create and close tickets in a browser. Use sample data only; this is a classroom demo without authentication or CSRF protection.

## Run locally

Install Docker Desktop, clone this repository, then run `docker compose up -d --build`. Open http://localhost:8001 (DEV) and http://localhost:8000 (PROD). Each has a separate named database volume. Stop with `docker compose down` to preserve data. Do not use `-v` if you want to keep it.

## Pipeline

GitHub Actions runs Flake8, Bandit (medium/high severity), pytest, builds DEV and PROD Docker images, starts each container, makes HTTP requests and checks data after container recreation, then sends a Slack notification using the repository secret `SLACK_WEBHOOK_URL`. The runner deployments are temporary test deployments, not a permanently hosted production service. Local Compose provides a persistent demonstration environment.

## Demonstration

Show the Actions run and actual job results, then create a ticket, close it, restart the container and verify persistence. Show the Slack message. Explain any failed or unverified steps honestly. Record with your own voice and captions as required by the assignment.
