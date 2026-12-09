# smd-app

Personal finance ledger for the command line: balances, spending and monthly reports from a CSV file.

## Run it

    uv run ledger balance
    uv run ledger spending

## Roadmap

- Monthly report of income and spending
- A database instead of a CSV file
- A web API and a dashboard

## Author

adamelbossati

## Run with Docker

1. Copy `.env.example` to `.env` and choose a password: `cp .env.example .env`
2. Start the API, PostgreSQL and the page: `docker compose up --build`
3. Load the transactions (with your password from `.env`):
   `DATABASE_URL=postgresql://ledger:<password>@localhost:5432/ledger uv run ledger import`
4. Open the page at http://localhost:8080. The API is at http://localhost:8000/api.

Stop with `docker compose down`. The data stays in the volume `pgdata`; `docker compose down -v` deletes it.