# Candidate Management System

A Python command-line application for registering and managing candidate records. Candidate information is stored in JSON, and qualified candidates can be exported to CSV.

## Features
- Register candidates with name, domain, experience, and assessment score.
- Store candidate records in a JSON file.
- View all candidates and search by full or partial name.
- Search is case-insensitive.
- Filter candidates with a score of 80 or above.
- Export qualified candidates to CSV.
- Validate input and handle common file and input errors.

## Project structure
```text
candidate-management-system/
├── candidate/
│   ├── __init__.py
│   ├── operations.py
│   └── storage.py
├── data/
│   └── candidates.json
├── exports/
├── main.py
├── .gitignore
└── README.md
```

## Requirements
- Python 3.10+
- No third-party packages

## Run
From this directory:
```bash
python main.py
```

The application reads and writes `data/candidates.json`. CSV exports are written to `exports/qualified_candidates.csv`.

## Concepts demonstrated
Functions, modules, lists, dictionaries, loops, conditions, input validation, exception handling, JSON, CSV, and `pathlib`.

## Sample data and privacy
The included records are fictional. Do not commit real candidate personal information to a public repository.

## Limitations
This is a single-user command-line demonstration. JSON storage is not suitable for concurrent or large-scale use. There is no authentication, encryption, edit/delete workflow, or audit history.

## Future improvements
Add update/delete operations, automated tests after learning a testing framework, classes after learning object-oriented programming, SQLite/PostgreSQL storage, and eventually a FastAPI interface.
