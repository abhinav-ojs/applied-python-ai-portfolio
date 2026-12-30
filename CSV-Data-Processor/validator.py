VALID_CATEGORIES = {"Image", "Video", "Text"} #  set of valid annotation categories
VALID_STATUSES = {"Accepted", "Rejected"}


def validate_record(record):

    errors = [] # instead of raising errors, we store descriptive error messages. We want to inspect multiple problems in a record rather than stop at the first one.

    # CSV records are purely strings and may be ill formatted strings, we need to validate by temporarily converting them into expected variable type and ckeaning them for proper formatting.
    
    try:
        if int(record["record_id"].strip()) <= 0:
            errors.append("Record ID must be a positive integer.")
    except(ValueError):
        errors.append("Record ID must be an Integer")

    if not record["annotator"].strip():
        errors.append("Annotator name is missing")

    if record["category"].strip().title() not in VALID_CATEGORIES:
            errors.append("Invalid category")

    if record["status"].strip().title() not in VALID_STATUSES:
            errors.append("Annotation verdict invalid.")

    try:
         if not 0 <= int(record["quality_score"].strip()) <= 100: 
            errors.append("Quality score must be in athe range 0 to 100. ")
    except(ValueError):
         errors.append("Quality score must be an Integer between 0 to 100.")
    return errors