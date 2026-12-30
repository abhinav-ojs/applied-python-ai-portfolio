# CSV Data Processor

A Python-based application for processing annotation records stored in CSV files. It validates input data, identifies invalid records, cleans the dataset, generates summary statistics, and exports processed results.

## Features

- **CSV Data Loading:** Reads annotation records using Python's CSV module.
- **Data Validation:** Checks records against defined validation rules and identifies invalid entries.
- **Data Cleaning:** Separates valid records from invalid records.
- **Statistical Reporting:** Generates summary statistics, including record counts, acceptance and rejection rates, and average quality scores.
- **Data Export:** Exports processed records in CSV and JSON formats.
- **Menu-Driven Interface:** Provides an interactive command-line interface for performing processing operations.

## Project Structure

```text
02-csv-data-processor/
│
├── data/
│   └── annotations.csv
│
├── output/
│
├── main.py
├── data_processor.py
├── validator.py
├── reporter.py
├── exporter.py
├── .gitignore
└── README.md
```

## Technologies Used

- Python
- CSV module
- JSON module
- pathlib
- Exception handling
- Python functions and modules

## Requirements

- Python 3.10 or later
- No external Python packages are currently required.

## How to Run

1. Clone or download this repository.
2. Open the `02-csv-data-processor` directory in your terminal.
3. Run the application:

```bash
python main.py
```

4. Follow the interactive menu to load, validate, clean, analyse, and export the annotation records.

## Processing Workflow

The application follows this general workflow:

1. Load the annotation dataset.
2. Validate individual records.
3. Identify valid and invalid records.
4. Clean the dataset by separating valid records.
5. Generate summary statistics.
6. Export processed data.

## Learning Objectives

This project demonstrates practical application of:

- Reading and processing structured CSV data.
- Working with dictionaries and lists.
- Validating user and dataset input.
- Handling invalid data and exceptions.
- Organising Python applications into reusable modules.
- Generating statistical summaries.
- Exporting data into different file formats.

## Current Limitations

- The application operates through a command-line interface.
- Processing is currently based on a predefined CSV schema.
- Data is processed locally without a database.
- Validation rules are defined in the application code.

## Future Improvements

Potential extensions include:

- Support for configurable validation rules.
- More detailed data quality reports.
- Processing larger datasets efficiently.
- A graphical user interface or web-based interface.
- Automated testing as testing concepts are introduced in the learning roadmap.

---

**Project Status:** Learning-stage application.