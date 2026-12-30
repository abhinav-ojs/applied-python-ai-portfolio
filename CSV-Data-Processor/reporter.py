def generate_statistics(records):

    total = len(records)
    if total == 0:
        statistics = {
                "total_records": "No Records",
                "accepted_records": "No Records",
                "rejected_records": "No Records",
                "acceptance_rate": "No Records",
                "rejection_rate": "No Records",
                "average_quality": "No Records",
                "annotator_counts": "No Records"
            }
        return statistics

    accepted = 0
    rejected = 0
    total_score = 0

    annotator_counts = {}

    for record in records:

        if record["status"] == "Accepted":
            accepted += 1

        elif record["status"] == "Rejected":
            rejected += 1

        try:
            total_score += int(record["quality_score"])
        except(ValueError):
            total_score += 0
            
        name = record["annotator"]

        annotator_counts[name] = annotator_counts.get(name, 0) + 1 # in first instance, let's say the 'name' is not present in the annotator_counts dict as it appears or the first time. 
        # The .get() method return 0, and 1 is added to it. The left hand syntax defined the 'name' key in the dictionary, and a value of 1 is stored against it.
        # Next time the same name appears, not the .get() fucntion returns 1, and 1 more is added and saved as the value of the same name.

    statistics = {
        "total_records": total,
        "accepted_records": accepted,
        "rejected_records": rejected,
        "acceptance_rate": round((accepted/total)*100,2),
        "rejection_rate": round((rejected/total)*100,2),
        "average_quality": round((total_score/total),2),
        "annotator_counts": annotator_counts
    }

    return statistics