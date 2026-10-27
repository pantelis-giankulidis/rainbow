import base64
import json
import os
from urllib.request import Request, urlopen


def event_message_graph_db_pipeline(payload):
    validate(payload)
    listeners = get_listeners(payload["dataset_name"])
    if listeners:
        payload["listeners"] = listeners
    return payload


def get_listeners(dataset_name):
    """Return datasets with graph edges pointing to the named dataset."""
    endpoint = os.getenv(
        "NEO4J_HTTP_URL", "http://neo4j:7474/db/neo4j/tx/commit"
    )
    username = os.getenv("NEO4J_USER", "neo4j")
    password = os.getenv("NEO4J_PASSWORD", "neo4jpassword")
    statement = (
        "MATCH (listener)-[]->(dataset) "
        "WHERE dataset.dataset_name = $dataset_name "
        "AND listener.dataset_name IS NOT NULL "
        "RETURN DISTINCT listener.dataset_name AS name"
    )
    body = json.dumps(
        {
            "statements": [
                {
                    "statement": statement,
                    "parameters": {"dataset_name": dataset_name},
                    "resultDataContents": ["row"],
                }
            ]
        }
    ).encode("utf-8")
    token = base64.b64encode(f"{username}:{password}".encode("utf-8")).decode("ascii")
    request = Request(
        endpoint,
        data=body,
        headers={
            "Authorization": f"Basic {token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
        method="POST",
    )
    with urlopen(request, timeout=5) as response:
        result = json.loads(response.read())

    errors = result.get("errors", [])
    if errors:
        raise RuntimeError(f"Neo4j query failed: {errors[0].get('message', 'unknown error')}")
    data = result.get("results", [{}])[0].get("data", [])
    return [row["row"][0] for row in data]


def validate(payload):
    from datetime import date

    required_keys = ("dataset_name", "business_date", "application", "owner")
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
