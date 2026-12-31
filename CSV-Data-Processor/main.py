from data_processor import load_dataset, process_dataset
from reporter import generate_data_quality_report
from exporter import cleaned_export_csv, invalid_export_csv, export_json

from pathlib import Path
from pprint import pprint


BASE_DIR = Path(__file__).parent
OUTPUT_DIR = BASE_DIR / "output"


def show_menu():

    print("\nCSV DATA PROCESSOR")
    print("=" * 30)
    print("1. Load dataset")
    print("2. Process records")
    print("3. Generate data quality report")
    print("4. Export valid records")
    print("5. Export invalid records with reasons")
    print("6. Export data quality report")
    print("7. Display invalid record count")
    print("8. Exit")

    return input("\nEnter your choice: ").strip()


def main():

    records = None
    valid_records = None
    invalid_records = None
    report = None
    OUTPUT_DIR.mkdir(exist_ok=True)

    while True:
        choice = show_menu()

        if choice == "1":
            try:
                records = load_dataset()
            except (OSError, UnicodeError) as error:
                print(f"\nCould not read the dataset: {error}")
                continue

            valid_records = None
            invalid_records = None
            report = None
            print("\nDataset loaded successfully.")
            print(f"Total raw records: {len(records)}")

        elif choice == "2":
            if records is None:
                print("\nPlease load the dataset first.")
            else:
                try:
                    valid_records, invalid_records = process_dataset(records)
                except (KeyError, TypeError, ValueError) as error:
                    print(f"\nCould not process the dataset: {error}")
                    continue

                report = None
                print("\nProcessing completed.")
                print(f"Valid records: {len(valid_records)}")
                print(f"Invalid records: {len(invalid_records)}")

        elif choice == "3":
            if records is None:
                print("\nPlease load the dataset first.")
            elif valid_records is None:
                print("\nPlease process the dataset first.")
            else:
                report = generate_data_quality_report(
                    records, valid_records, invalid_records
                )
                print("\nDATA QUALITY REPORT")
                print("=" * 30)
                pprint(report, sort_dicts=False)

        elif choice == "4":
            if valid_records is None:
                print("\nPlease process the dataset first.")
            elif not valid_records:
                print("\nThere are no valid records to export.")
            else:
                output_file = OUTPUT_DIR / "cleaned_records.csv"
                cleaned_export_csv(valid_records, output_file)
                print(f"\nValid records exported to: {output_file}")

        elif choice == "5":
            if invalid_records is None:
                print("\nPlease process the dataset first.")
            elif not invalid_records:
                print("\nThere are no invalid records to export.")
            else:
                output_file = OUTPUT_DIR / "invalid_records.csv"
                invalid_export_csv(invalid_records, output_file)
                print(f"\nInvalid records and validation reasons exported to: {output_file}")

        elif choice == "6":
            if report is None:
                print("\nPlease generate the data quality report first.")
            else:
                output_file = OUTPUT_DIR / "data_quality_report.json"
                export_json(report, output_file)
                print(f"\nData quality report exported to: {output_file}")

        elif choice == "7":
            if invalid_records is None:
                print("\nPlease process the dataset first.")
            else:
                print(f"\nInvalid records: {len(invalid_records)}")

        elif choice == "8":
            print("\nExiting CSV Data Processor. Goodbye!")
            break

        else:
            print("\nInvalid choice. Enter a number between 1 and 8.")


if __name__ == "__main__":
    main()
