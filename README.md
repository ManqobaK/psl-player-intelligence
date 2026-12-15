# PSL Player Intelligence MVP

Responsive web + Expo mobile starter for a South African PSL player intelligence platform.

## Start locally
1. Install Docker Desktop.
2. Copy `.env.example` to `.env`.
3. Run `docker compose up --build`.
4. Open http://localhost:3000 (web) and http://localhost:8000/docs (API).

The API seeds synthetic demonstration records. They are NOT real PSL players or official statistics.
For mobile, run `cd mobile && npm install && npx expo start`; set `EXPO_PUBLIC_API_URL` to your computer's LAN IP and port 8000.

## Data integration
Sportmonks adapter is a starting boundary only. Before enabling live ingestion, verify South African Premier League season coverage, player-stat depth, historical availability and commercial display/redistribution rights. Never commit API keys. See `.env.example`.

## Included
- Dashboard, player directory, individual player profiles, scouting filter.
- FastAPI endpoints for dashboard, clubs, player search, player profile, comparisons and scouting.
- PostgreSQL via Docker; SQLite fallback for local backend development.
- Expo React Native mobile starter using the same API.
- Provider provenance fields and transparent prototype performance index.

## Production work still required
Authentication and role permissions, admin console, saved scouting lists, provider sync jobs, Alembic migrations, monitoring, backups, security review, privacy/legal review, production hosting, and licensed real data.
