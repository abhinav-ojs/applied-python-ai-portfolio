import csv
import json

def cleaned_export_csv(records, output_file):

    if not records:
        print("No records to export.")
        return

    with output_file.open("w", encoding="utf-8", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=records[0].keys()
        )

        writer.writeheader()
        writer.writerows(records)


def export_json(report, output_file):

    with output_file.open("w", encoding="utf-8") as file:

        json.dump(report, file, indent=4)