"""Usage limits for the public demo: questions per day and estimated spend per month.

The counters live in a DynamoDB table, so every Lambda instance sees the same totals. Before a
question is answered, one question is taken from today's allowance and the worst-case cost of one
answer is reserved against the month's budget, in single conditional updates, so two requests at
once cannot both take the last place. After the answer, the reservation is replaced by the
estimated cost of the answer (or released if no answer was produced). The monthly total therefore
never passes the budget, as far as the token-based cost estimate is right.

Without a table (local runs, tests, the evaluation), no limit applies.
"""

from __future__ import annotations

import datetime as dt
import math
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, Protocol

MICRO = 1_000_000  # costs are stored as whole micro-dollars


class LimitReached(Exception):
    category = "demo_limit"


class Budget(Protocol):
    def reserve(self) -> None: ...

    def settle(self, cost_usd: float | None) -> None: ...


class Unlimited:
    def reserve(self) -> None:
        return None

    def settle(self, cost_usd: float | None) -> None:
        return None


def _micro(usd: float) -> int:
    return math.ceil(usd * MICRO)


@dataclass
class DynamoBudget:
    """`client` is a boto3 DynamoDB client (or a stand-in with the same two methods)."""

    client: Any
    table: str
    daily_questions: int
    monthly_budget_usd: float
    worst_case_usd: float
    today: Callable[[], dt.date] = lambda: dt.datetime.now(dt.UTC).date()

    def _keys(self) -> tuple[str, str]:
        day = self.today()
        return f"day#{day.isoformat()}", f"month#{day:%Y-%m}"

    def _update(self, key: str, expression: str, values: dict, condition: str | None = None):
        kwargs = {
            "TableName": self.table,
            "Key": {"pk": {"S": key}},
            "UpdateExpression": expression,
            "ExpressionAttributeValues": values,
        }
        if condition:
            kwargs["ConditionExpression"] = condition
        return self.client.update_item(**kwargs)

    def reserve(self) -> None:
        day, month = self._keys()
        worst = _micro(self.worst_case_usd)
        ceiling = _micro(self.monthly_budget_usd) - worst
        failed = self.client.exceptions.ConditionalCheckFailedException
        try:
            self._update(
                month,
                "ADD spent_micro_usd :worst",
                {":worst": {"N": str(worst)}, ":ceiling": {"N": str(ceiling)}},
                "attribute_not_exists(spent_micro_usd) OR spent_micro_usd <= :ceiling",
            )
        except failed:
            raise LimitReached(
                f"The public demo has used its ${self.monthly_budget_usd:.2f} budget for this "
                "month. It starts again on the 1st (UTC)."
            ) from None
        try:
            self._update(
                day,
                "ADD questions :one",
                {":one": {"N": "1"}, ":limit": {"N": str(self.daily_questions)}},
                "attribute_not_exists(questions) OR questions < :limit",
            )
        except failed:
            self._update(month, "ADD spent_micro_usd :back", {":back": {"N": str(-worst)}})
            raise LimitReached(
                f"The public demo has answered its {self.daily_questions} questions for today. "
                "It starts again at midnight (UTC)."
            ) from None

    def settle(self, cost_usd: float | None) -> None:
        """Replace the reservation with the answer's estimated cost. Without an estimate (an
        error part-way, or a model with no listed price) the worst case stays counted."""
        if cost_usd is None:
            return
        _, month = self._keys()
        change = _micro(cost_usd) - _micro(self.worst_case_usd)
        self._update(month, "ADD spent_micro_usd :change", {":change": {"N": str(change)}})

    def usage(self) -> dict[str, float]:
        day, month = self._keys()
        today = self.client.get_item(TableName=self.table, Key={"pk": {"S": day}}).get("Item", {})
        spent = self.client.get_item(TableName=self.table, Key={"pk": {"S": month}}).get("Item", {})
        return {
            "questions_today": int(today.get("questions", {}).get("N", 0)),
            "daily_questions": self.daily_questions,
            "spent_this_month_usd": int(spent.get("spent_micro_usd", {}).get("N", 0)) / MICRO,
            "monthly_budget_usd": self.monthly_budget_usd,
        }
