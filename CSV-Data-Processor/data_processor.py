import csv
from pathlib import Path
from validator import validate_record

BASE_DIR = Path(__file__).parent
INPUT_FILE = BASE_DIR / "data" / "annotations.csv"


def load_dataset():

    with INPUT_FILE.open("r", encoding="utf-8", newline="") as file:

        reader = csv.DictReader(file)

        records = list(reader)  # A list of dictionaries. DictReder return each row as a dictionary with key-value pair.

    return records

def clean_record(record):

    cleaned = {
        "record_id": int(record["record_id"]),
        "annotator": record["annotator"].strip().title(),  # remove leading and trailing spaces and capitalise each word.
        "category": record["category"].strip().title(),
        "status": record["status"].strip().title(),
        "quality_score": float(record["quality_score"])
    }

    return cleaned


def process_dataset(records):

    valid_records = []
    invalid_records = []

    for record in records:

        errors = validate_record(record)

        if errors:
            invalid_records.append({
                "record": record,
                "errors": errors
            })

        else:
            cleaned = clean_record(record)
            valid_records.append(cleaned)

    return valid_records, invalid_records