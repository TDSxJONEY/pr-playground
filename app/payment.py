from __future__ import annotations

import uuid
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from decimal import Decimal

from .models import Order


@dataclass(frozen=True)
class PaymentReceipt:
    transaction_id: str
    amount: Decimal
    succeeded: bool
    failure_reason: str | None = None


class PaymentGateway(ABC):
    @abstractmethod
    def charge(self, order: Order, amount: Decimal) -> PaymentReceipt: ...

    @abstractmethod
    def refund(self, order: Order, amount: Decimal) -> PaymentReceipt: ...


class FakePaymentGateway(PaymentGateway):
    def __init__(self, *, decline_when_total_exceeds: Decimal | None = None) -> None:
        self.decline_when_total_exceeds = decline_when_total_exceeds
        self.charges: list[tuple[str, Decimal]] = []

    def charge(self, order: Order, amount: Decimal) -> PaymentReceipt:
        self.charges.append((order.order_id, amount))
        limit = self.decline_when_total_exceeds
        if limit is not None and amount > limit:
            return PaymentReceipt(
                transaction_id=self._transaction_id(),
                amount=amount,
                succeeded=False,
                failure_reason=f"amount {amount} exceeds limit {limit}",
            )
        return PaymentReceipt(
            transaction_id=self._transaction_id(),
            amount=amount,
            succeeded=True,
        )

    def refund(self, order: Order, amount: Decimal) -> PaymentReceipt:
        return PaymentReceipt(
            transaction_id=self._transaction_id(),
            amount=amount,
            succeeded=True,
        )

    @staticmethod
    def _transaction_id() -> str:
        return f"txn_{uuid.uuid4().hex[:12]}"


@dataclass
class PaymentLedger:
    entries: list[tuple[str, Decimal, bool]] = field(default_factory=list)

    def record(self, order_id: str, amount: Decimal, succeeded: bool) -> None:
        self.entries.append((order_id, amount, succeeded))