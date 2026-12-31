# CSV Data Processor

A Python-based command-line application for processing annotation records stored in a CSV file. It validates input data, separates valid and invalid records, produces a data-quality report, and exports results for review.

## Features

- **CSV Data Loading:** Reads annotation records using Python's CSV module.
- **Data Validation:** Checks record IDs, annotator names, categories, statuses, and quality scores.
- **Data Cleaning:** Normalises valid records and separates invalid entries.
- **Validation Feedback:** Retains original values and validation messages for each invalid row.
- **Data Quality Reporting:** Summarises total, valid and invalid records; valid/invalid rates; acceptance and rejection statistics for valid records; average quality score; and validation-error counts.
- **Separate Exports:** Exports cleaned records to CSV, invalid records with reasons to CSV, and the full report to JSON.
- **Menu-Driven Interface:** Guides the user through the workflow.

## Project Structure

```text
CSV-Data-Processor/
├── data/
│   └── annotations.csv
├── output/                  # Generated exports (created at runtime)
├── main.py                  # Menu and application flow
├── data_processor.py        # Loading and processing
├── validator.py             # Validation rules
├── reporter.py              # Summary and data-quality reporting
├── exporter.py              # CSV and JSON exports
└── README.md
```

## Requirements

- Python 3.10 or later
- No external Python packages are required.

## How to Run

1. Open the `CSV-Data-Processor` directory in a terminal.
2. Run:

```bash
python main.py
```

3. Use the menu to load and process the sample dataset, generate the report, and export results.

## Processing Workflow

1. Load the annotation CSV file.
2. Validate each record against the rules in `validator.py`.
3. Separate valid records from invalid records.
4. Normalise valid records.
5. Generate a report combining dataset-level quality measures, statistics for valid records, and a breakdown of validation messages.
6. Export valid records, invalid records with reasons, or the JSON report.

## Output Files

The application creates an `output` directory when it runs.

| File | Contents |
|---|---|
| `cleaned_records.csv` | Normalised valid records |
| `invalid_records.csv` | Original invalid row values plus validation messages |
| `data_quality_report.json` | Dataset summary, valid-record statistics, and validation-error breakdown |

The report distinguishes between dataset-level quality (valid versus invalid rows) and annotation statistics calculated only from valid rows.

## Current Limitations

- The application uses a predefined CSV schema and a fixed input file path.
- Validation rules are defined in code.
- Data is processed locally and is not stored in a database.
- The interface is command-line based; there is no GUI or packaged Windows executable.
- Automated tests have not yet been added.

## Learning Objectives

This project demonstrates reading structured CSV data, validating and cleaning records, handling exceptions, organising code into modules, calculating summary statistics, and exporting results in CSV and JSON formats.

---

**Project Status:** Learning-stage application.
