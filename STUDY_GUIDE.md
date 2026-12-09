# Study Guide: Network Traffic Monitor

## Request flow

The browser loads index.html through FastAPI. The interface fetches the bundled sample or accepts imported JSON, sends it to POST /api/analyze, and renders the returned result. The API saves analysis output in the SQLite runs table. /api/history lists runs, /api/runs/{id} reopens one, and /api/export/{id} returns CSV.

## Main backend functions

- app.py connect creates or opens runs.db and initializes the runs table. analyze enforces the record-count limit, calls the engine, and saves the result. The other routes read sample data, list and reopen reports, and export CSV.
- engine.py review validates input and applies the application rule. Invalid values raise ValueError, which the API turns into an HTTP 400 response.

## Input schema

A flow has ISO timestamp, source, destination, protocol, direction, and non-negative byte count.

## Analysis logic

review validates timestamps, endpoint labels, direction, protocol, and byte count. It returns each validated record plus per-protocol count, byte total, and share. The browser calculates totals, trend points, top devices, and filters from the returned flow list.

## Dashboard logic

The range selector switches between all records and the latest six. Search and direction filters select visible connections. Clicking a connection fills the detail panel. Import parses a JSON flow list; CSV export downloads visible dataset records.

## Security concepts

- Validate data types and limits before processing.
- Use parameterized SQLite queries so values are not treated as SQL syntax.
- Use textContent in the browser to show imported values as text rather than executable markup.
- CSV formula-leading values are prefixed by the export route to reduce spreadsheet formula injection risk.
- The development server binds to localhost and has no authentication; do not expose it on a network.

These are recorded flow summaries. The app does not capture packets, inspect payloads, or collect credentials.

## Interview walkthrough

Start with the analyze route. Explain how it validates the request, calls review, stores the report, and returns the run ID. Then walk through one analysis rule and one browser control. Explain one limitation so that the finding is presented with appropriate scope.
