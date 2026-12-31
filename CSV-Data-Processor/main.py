from data_processor import load_dataset, process_dataset
from reporter import generate_statistics
from exporter import cleaned_export_csv, invalid_export_csv, export_json

from pathlib import Path


BASE_DIR = Path(__file__).parent
OUTPUT_DIR = BASE_DIR / "output"


def show_menu():

    print("\nCSV DATA PROCESSOR")
    print("=" * 30)

    print("1. Load dataset")
    print("2. Process records")
    print("3. Generate statistics")
    print("4. Export valid records")
    print("5. Export invalid records with reasons")
    print("6. Export statistics")
    print("7. Display invalid record count")
    print("8. Exit")

    return input("\nEnter your choice: ").strip()


def main():

    # Application state
    records = None
    valid_records = None
    invalid_records = None
    statistics = None

    OUTPUT_DIR.mkdir(exist_ok=True)

    while True:

        choice = show_menu()

        # OPTION 1: LOAD DATASET
        if choice == "1":

            try:
                records = load_dataset()
            except (OSError, UnicodeError) as error:
                print(f"\nCould not read the dataset: {error}")
                continue

            # Reset results from previous dataset
            valid_records = None
            invalid_records = None
            statistics = None

            print("\nDataset loaded successfully.")
            print(f"Total raw records: {len(records)}")

        # OPTION 2: PROCESS DATASET
        elif choice == "2":

            if records is None:
                print("\nPlease load the dataset first.")

            else:
                try:
                    valid_records, invalid_records = process_dataset(records)
                except (KeyError, TypeError, ValueError) as error:
                    print(f"\nCould not process the dataset: {error}")
                    continue

                # Previous statistics are now outdated
                statistics = None

                print("\nProcessing completed.")
                print(f"Valid records: {len(valid_records)}")
                print(f"Invalid records: {len(invalid_records)}")

        # OPTION 3: GENERATE STATISTICS
        elif choice == "3":

            if records is None:
                print("\nPlease load the dataset first.")

            elif valid_records is None:
                print("\nPlease process the dataset first.")

            else:
                statistics = generate_statistics(valid_records)

                print("\nStatistics:")
                print("-" * 30)
                print(statistics)

        # OPTION 4: EXPORT CLEANED RECORDS
        elif choice == "4":

            if valid_records is None:
                print("\nPlease process the dataset first.")

            elif not valid_records:
                print("\nThere are no valid records to export.")

            else:
                output_file = OUTPUT_DIR / "cleaned_records.csv"
                cleaned_export_csv(valid_records, output_file)
                print(f"\nValid records exported to: {output_file}")

        # OPTION 5: EXPORT INVALID RECORDS AND REASONS
        elif choice == "5":

            if invalid_records is None:
                print("\nPlease process the dataset first.")

            elif not invalid_records:
                print("\nThere are no invalid records to export.")

            else:
                output_file = OUTPUT_DIR / "invalid_records.csv"
                invalid_export_csv(invalid_records, output_file)
                print(f"\nInvalid records and validation reasons exported to: {output_file}")

        # OPTION 6: EXPORT STATISTICS
        elif choice == "6":

            if statistics is None:
                print("\nPlease generate statistics first.")

            else:
                output_file = OUTPUT_DIR / "annot_stats.json"
                export_json(statistics, output_file)
                print(f"\nStatistics exported to: {output_file}")

        # OPTION 7: DISPLAY INVALID RECORD COUNT
        elif choice == "7":

            if invalid_records is None:
                print("\nPlease process the dataset first.")

            else:
                print(f"\nInvalid records: {len(invalid_records)}")

        # OPTION 8: EXIT
        elif choice == "8":

            print("\nExiting CSV Data Processor. Goodbye!")
            break

        else:
            print("\nInvalid choice. Enter a number between 1 and 8.")


if __name__ == "__main__":
    main()
