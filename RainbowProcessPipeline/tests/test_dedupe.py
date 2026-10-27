from unittest.mock import patch

from app import dedupe


def test_claim_uses_conditional_atomic_update():
    with patch.object(dedupe._table, "update_item") as update_item:
        lease = dedupe.claim_message("message-1")

    assert lease is not None
    assert lease.dedupe_key == "message-1"
    assert lease.token
    assert "attribute_not_exists(dedupe_key) OR expires_at < :now" in update_item.call_args.kwargs[
        "ConditionExpression"
    ]


def test_busy_or_completed_claim_is_not_acquired():
    from botocore.exceptions import ClientError

    error = ClientError(
        {"Error": {"Code": "ConditionalCheckFailedException", "Message": "condition failed"}},
        "UpdateItem",
    )
    with patch.object(dedupe._table, "update_item", side_effect=error):
        assert dedupe.claim_message("message-1") is None


def test_completion_is_fenced_by_lease_token():
    with patch.object(dedupe._table, "update_item") as update_item:
        dedupe.complete_claim("message-1", "token-1")

    assert "lease_token = :token" in update_item.call_args.kwargs["ConditionExpression"]
