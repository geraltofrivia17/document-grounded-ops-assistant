import datetime as dt

import pytest
from fastapi.testclient import TestClient

from ops_assistant.api import create_app
from ops_assistant.budget import DynamoBudget, LimitReached, Unlimited
from ops_assistant.config import load_settings


class FakeDynamo:
    """The two DynamoDB calls the budget makes, with conditions evaluated like DynamoDB."""

    class exceptions:  # noqa: N801 - mirrors boto3's client.exceptions
        class ConditionalCheckFailedException(Exception):
            pass

    def __init__(self) -> None:
        self.items: dict[str, dict[str, int]] = {}

    def update_item(self, **kw):
        key = kw["Key"]["pk"]["S"]
        _, attribute, placeholder = kw["UpdateExpression"].split()
        item = self.items.setdefault(key, {})
        values = {k: int(v["N"]) for k, v in kw["ExpressionAttributeValues"].items()}
        condition = kw.get("ConditionExpression")
        if condition and attribute in item:
            current = item[attribute]
            if "<=" in condition and not current <= values[":ceiling"]:
                raise self.exceptions.ConditionalCheckFailedException()
            if " < " in condition and not current < values[":limit"]:
                raise self.exceptions.ConditionalCheckFailedException()
        item[attribute] = item.get(attribute, 0) + values[placeholder]
        return {}

    def get_item(self, **kw):
        item = self.items.get(kw["Key"]["pk"]["S"])
        return {"Item": {k: {"N": str(v)} for k, v in item.items()}} if item else {}


def budget(fake: FakeDynamo, daily: int = 3, monthly: float = 0.01, worst: float = 0.002):
    return DynamoBudget(fake, "t", daily, monthly, worst, today=lambda: dt.date(2026, 12, 12))


def test_daily_limit_refuses_the_next_question_and_releases_its_reservation():
    fake = FakeDynamo()
    limits = budget(fake, daily=2, monthly=1.0)
    for _ in range(2):
        limits.reserve()
        limits.settle(0.0002)
    with pytest.raises(LimitReached, match="2 questions for today"):
        limits.reserve()
    assert fake.items["day#2026-12-12"]["questions"] == 2
    assert fake.items["month#2026-12"]["spent_micro_usd"] == 400


def test_monthly_budget_is_never_passed_even_at_the_worst_case():
    fake = FakeDynamo()
    limits = budget(fake, daily=100, monthly=0.01, worst=0.002)
    answered = 0
    with pytest.raises(LimitReached, match="budget for this month"):
        while True:
            limits.reserve()
            limits.settle(None)  # no estimate: the worst case stays counted
            answered += 1
    assert answered == 5
    assert fake.items["month#2026-12"]["spent_micro_usd"] == 10_000


def test_settle_replaces_the_reservation_with_the_estimate():
    fake = FakeDynamo()
    limits = budget(fake, monthly=1.0)
    limits.reserve()
    assert fake.items["month#2026-12"]["spent_micro_usd"] == 2000
    limits.settle(0.00015)
    assert fake.items["month#2026-12"]["spent_micro_usd"] == 150
    assert limits.usage() == {
        "questions_today": 1,
        "daily_questions": 3,
        "spent_this_month_usd": 0.00015,
        "monthly_budget_usd": 1.0,
    }


def test_settings_carry_the_agreed_demo_limits():
    limits = load_settings(environ={}).demo
    assert (limits.daily_questions, limits.monthly_budget_usd) == (50, 1.0)


def test_api_answers_429_once_the_limit_is_reached(make_pipeline):
    fake = FakeDynamo()
    app = create_app(make_pipeline(), budget=budget(fake, daily=1, monthly=1.0))
    client = TestClient(app, raise_server_exceptions=False)
    question = {"question": "What mileage rate can I claim for my own car?"}
    assert client.post("/ask", json=question).status_code == 200
    refused = client.post("/ask", json=question)
    assert refused.status_code == 429
    assert refused.json()["error"]["category"] == "demo_limit"
    assert client.get("/health").json()["limits"]["questions_today"] == 1


def test_without_a_table_there_is_no_limit(make_pipeline):
    client = TestClient(create_app(make_pipeline(), budget=Unlimited()))
    question = {"question": "What mileage rate can I claim?"}
    for _ in range(3):
        assert client.post("/ask", json=question).status_code == 200
    assert client.get("/health").json()["limits"] is None
