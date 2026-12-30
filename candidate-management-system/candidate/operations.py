import csv
from pathlib import Path


def add_candidate(candidates, name, domain, experience, score):
    if not name.strip():
        raise ValueError("Candidate name cannot be empty.")
    if not domain.strip():
        raise ValueError("Candidate domain cannot be empty.")
    if experience < 0:
        raise ValueError("Experience cannot be negative.")
    if not 0 <= score <= 100:
        raise ValueError("Score must be between 0 and 100.")

    if candidates:
        candidate_id = max(candidate["id"] for candidate in candidates) + 1
    else:
        candidate_id = 1

    candidate = {
        "id": candidate_id,
        "name": name.strip(),
        "domain": domain.strip(),
        "experience": experience,
        "score": score
    }
    candidates.append(candidate)
    return candidate


def search_candidate(candidates, name):
    search_text = name.strip().lower()
    results = []
    for candidate in candidates:
        if search_text in candidate["name"].lower():
            results.append(candidate)
    return results


def get_qualified_candidates(candidates, threshold=80):
    qualified = []
    for candidate in candidates:
        if candidate["score"] >= threshold:
            qualified.append(candidate)
    return qualified


def export_candidates_to_csv(candidates):
    export_folder = Path(__file__).resolve().parent.parent / "exports"
    export_folder.mkdir(parents=True, exist_ok=True)
    file_path = export_folder / "qualified_candidates.csv"
    fields = ["id", "name", "domain", "experience", "score"]

    with file_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for candidate in candidates:
            writer.writerow(candidate)

    return file_path
