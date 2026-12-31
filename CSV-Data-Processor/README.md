# CSV Data Processor

A Python-based command-line application for processing annotation records stored in a CSV file. It validates input data, separates valid and invalid records, generates summary statistics, and exports the results for further review.

## Features

- **CSV Data Loading:** Reads annotation records using Python's CSV module.
- **Data Validation:** Checks record IDs, annotator names, categories, statuses, and quality scores.
- **Data Cleaning:** Normalises valid records and separates invalid entries.
- **Validation Feedback:** Retains the original values and records all validation messages for each invalid row.
- **Statistical Reporting:** Calculates record counts, acceptance and rejection rates, average quality scores, and per-annotator counts for valid records.
- **Separate Exports:** Exports cleaned records to CSV, invalid records with validation reasons to CSV, and statistics to JSON.
- **Menu-Driven Interface:** Guides the user through loading, processing, reporting, and exporting.

## Project Structure

```text
CSV-Data-Processor/
├── data/
│   └── annotations.csv
├── output/                  # Generated exports (created at runtime)
├── main.py                  # Menu and application flow
├── data_processor.py        # Loading and processing
├── validator.py             # Validation rules
├── reporter.py              # Summary statistics
├── exporter.py              # CSV and JSON exports
└── README.md
```

## Technologies Used

- Python
- CSV and JSON standard-library modules
- pathlib
- Functions, dictionaries, lists, and modules
- Exception handling

## Requirements

- Python 3.10 or later
- No external Python packages are required.

## How to Run

1. Clone or download this repository.
2. Open the `CSV-Data-Processor` directory in a terminal.
3. Run:

```bash
python main.py
```

4. Follow the menu to load and process the sample dataset, inspect the summary, and export the results.

## Processing Workflow

1. Load the annotation CSV file.
2. Validate each record against the rules in `validator.py`.
3. Separate valid records from invalid records.
4. Normalise valid records.
5. Generate summary statistics from valid records.
6. Export valid records, invalid records with validation reasons, or statistics.

## Output Files

The application creates an `output` directory when it runs.

| File | Contents |
|---|---|
| `cleaned_records.csv` | Normalised valid records |
| `invalid_records.csv` | Original invalid row values plus a `validation_errors` column |
| `annot_stats.json` | Summary statistics for valid records |

The invalid-record export is intended to make data-quality issues reviewable rather than silently discarding rejected rows.

## Current Limitations

- The application uses a predefined CSV schema and a fixed input file path.
- Validation rules are defined in code.
- Data is processed locally and is not stored in a database.
- Statistics are calculated from valid records only.
- The interface is command-line based; there is no GUI or packaged Windows executable.
- Automated tests have not yet been added.

## Learning Objectives

This project demonstrates reading structured CSV data, validating and cleaning records, handling exceptions, organising code into modules, calculating summary statistics, and exporting results in CSV and JSON formats.

---

**Project Status:** Learning-stage application.
