# Automated Reporting Tool — Sales CSV to KPI Report

Self-made portfolio project by Mohammed Abdelsalam. All sample data is synthetic; no client data.

## Problem
Turning a raw sales export into a readable summary by hand is slow and error-prone. This tool produces the KPIs and a shareable report in one command.

## What it does
- Reads sales CSV (`date,product,region,quantity,unit_price`), skips malformed rows
- Computes total revenue, order count, average order value, revenue by product and region
- Writes a standalone HTML report with inline SVG bar charts plus a JSON summary

## How to run
```bash
python3 report.py sample_sales.csv -o sample_report.html --json sample_summary.json
python3 -m unittest -v
```
No external dependencies (Python 3 standard library only). Open `sample_report.html` in a browser.

## Sample output
```
Revenue 1,416.25 | orders 6 | avg 236.04
```

## Limitations
- Fixed input columns; other schemas need a small mapping change
- Charts are simple bars (no time series yet)
- No currency conversion or tax handling
