from pathlib import Path
import json
from api_client import fetch_post

def extraction(posts):
    records = []

    for item in posts:
        record = {}
        record["userId"] = item.get("userId","NA") # Returns NA only if the Key is missing.
        # record["userId"] = item.get("userId") or "NA" --> If the Value retrieved is falsy (None, "", 0, False, etc.), it will use "NA" instead.
        record["id"] = item.get("id","NA")
        record["title"] = item.get("title","NA")
        record["body"] = item.get("body","NA")
        records.append(record)

    return records

def save_records(records):
    PATH = Path(__file__).parent/"output"/"posts.json"
    PATH.parent.mkdir(parents=True, exist_ok=True)
    with PATH.open("w",encoding = "utf-8") as file:
        json.dump(records, file, indent = 4)

def main():
    print("EXTERNAL API DATA COLLECTOR")
    print("="*30)

    response = fetch_post()
    if response is None:
        print("Data collection stopped due to request failure.")
        return
    
    print("\nRequest Succesful")
    print(response.status_code)

    posts = response.json()
    
    print("\nRecords retrieved: ", len(posts))

    print("\nExtracting required fields...")
    print("")
    
    records = extraction(posts)

    print("Saving records...")
    
    save_records(records)
    
    print("Records saved successfully.")



if __name__ == "__main__":
    main()

    