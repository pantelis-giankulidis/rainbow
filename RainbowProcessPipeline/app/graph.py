from datetime import date


def validate(payload):
    required_keys = ("dataset_name", "business_date", "application", "owner", "dependencies")
    if not isinstance(payload, dict):
        raise ValueError("Event message must be an object")

    for key in required_keys:
        if key not in payload:
            raise ValueError(f"Event message doesn't have {key}")

    dataset_name = payload["dataset_name"]
    if not isinstance(dataset_name, str) or len(dataset_name) < 4:
        raise ValueError("Value for dataset_name must be a string of at least 4 characters")

    business_date = payload["business_date"]
    if not isinstance(business_date, str):
        raise ValueError("Value for business_date must be a valid date in yyyy-mm-dd format")
    try:
        parsed_date = date.fromisoformat(business_date)
    except ValueError as exc:
        raise ValueError("Value for business_date must be a valid date in yyyy-mm-dd format") from exc
    if parsed_date.isoformat() != business_date:
        raise ValueError("Value for business_date must be a valid date in yyyy-mm-dd format")

    dependencies = payload["dependencies"]
    if isinstance(dependencies, bool) or not isinstance(dependencies, int) or dependencies < 0:
        raise ValueError("Value for dependencies must be a non-negative integer")


def event_message_graph_db_pipeline(payload):
    validate(payload)
    payload["upward"] = "1"
    return payload
