"""The data the application works with."""

from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass(frozen=True)
class Transaction:
    """One movement of money in one account. Negative amounts are money going out.

    `id` is the transaction's number in the database, or None if it isn't stored yet.
    """

    date: date
    account: str
    description: str
    category: str
    amount: Decimal
    id: int | None = None
