# Network Traffic Monitor

![Traffic chart and summary](docs/screenshots/01-dashboard.png)

This app summarizes flow records from a file. It does not capture packets or watch a live network.

It is a focused version of the **Network Traffic Analyzer** idea in the 70-project list (Beginner, overall item 9).

## Run

Requires Python 3.10 or later. In PowerShell:

~~~powershell
./start.ps1
~~~

Open http://127.0.0.1:8000. Load the sample, then choose Analyze records.

## Example

The sample contains 12 records and 343,160 bytes. The page shows totals by direction and protocol. A busy time in the chart is a clue to compare with an authorized capture. It is not evidence of data theft.

## Screenshots

### Traffic summary
![Traffic summary](docs/screenshots/01-dashboard.png)

### Inbound flows
![Inbound records](docs/screenshots/02-inbound-connections.png)

### Recent records
![Recent flow filter](docs/screenshots/03-recent-traffic.png)

### Flow details
![Flow details](docs/screenshots/04-flow-details.png)

### Import
![Import flows](docs/screenshots/05-import-flows.png)

## Tests and limits

Run python -m unittest discover -s tests -v. Records are only as accurate as the input file. No packet contents or process details are collected.

MIT License.