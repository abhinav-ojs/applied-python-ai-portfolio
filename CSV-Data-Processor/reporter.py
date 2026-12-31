def generate_statistics(records):

    total = len(records)
    accepted = 0
    rejected = 0
    total_score = 0
    annotator_counts = {}

    for record in records:
        if record["status"] == "Accepted":
            accepted += 1
        elif record["status"] == "Rejected":
            rejected += 1

        total_score += float(record["quality_score"])
        name = record["annotator"]
        annotator_counts[name] = annotator_counts.get(name, 0) + 1

    if total == 0:
        return {
            "total_records": 0,
            "accepted_records": 0,
            "rejected_records": 0,
            "acceptance_rate": 0,
            "rejection_rate": 0,
            "average_quality": 0,
            "annotator_counts": {}
        }

    return {
        "total_records": total,
        "accepted_records": accepted,
        "rejected_records": rejected,
        "acceptance_rate": round((accepted / total) * 100, 2),
        "rejection_rate": round((rejected / total) * 100, 2),
        "average_quality": round(total_score / total, 2),
        "annotator_counts": annotator_counts
    }


def generate_data_quality_report(records, valid_records, invalid_records):

    total = len(records)
    valid_count = len(valid_records)
    invalid_count = len(invalid_records)
    error_counts = {}

    for item in invalid_records:
        for error in item["errors"]:
            error_counts[error] = error_counts.get(error, 0) + 1

    return {
        "dataset_summary": {
            "total_records": total,
            "valid_records": valid_count,
            "invalid_records": invalid_count,
            "valid_rate": round((valid_count / total) * 100, 2) if total else 0,
            "invalid_rate": round((invalid_count / total) * 100, 2) if total else 0
        },
        "valid_record_statistics": generate_statistics(valid_records),
        "validation_error_breakdown": error_counts
    }
