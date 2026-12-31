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


def invalid_export_csv(invalid_records, output_file):

    if not invalid_records:
        print("No invalid records to export.")
        return

    # Keep the original input fields and add a readable explanation.
    fieldnames = list(invalid_records[0]["record"].keys())
    fieldnames.append("validation_errors")

    with output_file.open("w", encoding="utf-8", newline="") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for item in invalid_records:
            row = item["record"].copy()
            row["validation_errors"] = "; ".join(item["errors"])
            writer.writerow(row)


def export_json(report, output_file):

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)
