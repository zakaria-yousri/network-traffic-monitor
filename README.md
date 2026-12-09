# Network Traffic Monitor

Offline analysis of timestamped flow records. It does not capture packets or monitor live traffic.

![Traffic dashboard](docs/screenshots/01-dashboard.png)

**Project-list connection:** related to **Network Traffic Analyzer**, Beginner, section item **#6** and overall item **#9**. This focused version analyzes imported flows rather than capturing packets.

## Features

- Traffic volume trends and inbound/outbound totals.
- Protocol distribution, top communicating devices, searchable connection table.
- JSON import, CSV export, SQLite report history.

## Run on Windows

Requires Python 3.10+. In PowerShell:

~~~powershell
./start.ps1
~~~

Open http://127.0.0.1:8000. Each record includes timestamp, source, destination, protocol, direction, and non-negative bytes. First run installs dependencies. Saved reports stay in local runs.db.

## Investigation example

- **Observation:** the 12-record synthetic batch totals 343,160 bytes: 207,420 inbound and 135,740 outbound; TCP accounts for 338,100 bytes.
- **Evidence:** dashboard totals, protocol distribution, timestamps, endpoints, and byte counts can be reviewed and exported.
- **Inference:** a large sample flow around 11:05 is worth comparing with an authorized capture and expected baseline.
- **Limit:** the bundled records are synthetic and contain no payload or process identity. A volume spike alone does not establish exfiltration or malicious activity.

## Result summary

The dashboard computes metrics from loaded records, supports time and direction filters, and saves analysis history in SQLite. sample.json is reproducible demo input.

## API and tests

GET /api/sample · POST /api/analyze · GET /api/history · GET /api/runs/{id} · GET /api/export/{id}

~~~powershell
python -m unittest discover -s tests -v
~~~

See STUDY_GUIDE.md. MIT License.

## Screenshots

Captured from the running app at 1920 × 1080.

### Traffic overview

A time-series summary makes changes in the imported sample easier to spot.

![Traffic overview](docs/screenshots/01-dashboard.png)

### Inbound connections

This captured filter isolates inbound flow records and their byte totals.

![Inbound connections](docs/screenshots/02-inbound-connections.png)

### Recent records

A shorter time window narrows the table to the latest records.

![Recent records](docs/screenshots/03-recent-traffic.png)

### Flow details

The selected record exposes its endpoints, protocol, direction, and bytes.

![Flow details](docs/screenshots/04-flow-details.png)

### Import dialog

The importer demonstrates adding a local flow dataset without packet capture.

![Import dialog](docs/screenshots/05-import-flows.png)
