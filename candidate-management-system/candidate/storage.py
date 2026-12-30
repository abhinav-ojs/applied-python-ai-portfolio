import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "candidates.json"


def load_candidates():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not DATA_FILE.exists():
        save_candidates([])
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            candidates = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError("Candidate data file contains invalid JSON.") from error

    if not isinstance(candidates, list):
        raise ValueError("Candidate data must be a list.")
    return candidates


def save_candidates(candidates):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(candidates, file, indent=4, ensure_ascii=False)
        file.write("\n")
