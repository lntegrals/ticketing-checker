# Ticketing CSV Readiness Checker

A lightweight tool that validates ticketing CSV files before ingestion.

## What it checks
- Missing required fields
- Null values
- Duplicate rows
- Invalid emails
- Overall readiness score

## Example

Input:
- messy CSV with missing values, duplicates, bad emails

Output:
- 
=== READINESS REPORT ===
missing_fields: []
null_counts: {'email': 1, 'first_name': 1, 'last_name': 0}
duplicates: 1
invalid_emails: 2
score: 94

## Why I built this
Fan data pipelines depend heavily on clean ingestion.
This tool helps identify issues before data is processed.

## Run locally
```bash
python checker.py