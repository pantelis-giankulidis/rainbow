def event_message_graph_db_pipeline(payload):
    validate(payload)
    payload["upward"] = "1"
    payload["downward"] = "2"
    return payload

