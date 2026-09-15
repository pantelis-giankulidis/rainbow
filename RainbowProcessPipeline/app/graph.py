def validate(payload):
    if "process_name" not in payload.keys():
        raise Exception("Event message doesn't have process name")

    if "business_date" not in payload.keys():
        raise Exception("Event message doesn't have business date")


def event_message_graph_db_pipeline(payload):
    validate(payload)
    payload["upward"] = "1"
    return payload