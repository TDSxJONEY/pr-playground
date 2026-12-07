from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from decimal import Decimal
from enum import Enum


class OrderState(str, Enum):
    PENDING = "pending"
    VALIDATED = "validated"
    PAID = "paid"
    FULFILLED = "fulfilled"
    CANCELLED = "cancelled"


VALID_TRANSITIONS: dict[OrderState, tuple[OrderState, ...]] = {
    OrderState.PENDING: (OrderState.VALIDATED, OrderState.CANCELLED),
    OrderState.VALIDATED: (OrderState.PAID, OrderState.CANCELLED),
    OrderState.PAID: (OrderState.FULFILLED, OrderState.CANCELLED),
    OrderState.FULFILLED: (),
    OrderState.CANCELLED: (),
}


class InvalidTransitionError(Exception):
    def __init__(self, current: OrderState, target: OrderState) -> None:
        super().__init__(f"cannot transition from {current.value} to {target.value}")
        self.current = current
        self.target = target


@dataclass(frozen=True)
class OrderItem:
    sku: str
    quantity: int
    unit_price: Decimal

    @property
    def line_total(self) -> Decimal:
        return (self.unit_price * self.quantity).quantize(Decimal("0.01"))


@dataclass
class Order:
    order_id: str
    customer_id: str
    items: list[OrderItem] = field(default_factory=list)
    state: OrderState = OrderState.PENDING
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    @property
    def total(self) -> Decimal:
        return sum((item.line_total for item in self.items), Decimal("0.00"))

    def can_transition_to(self, next_state: OrderState) -> bool:
        return next_state in VALID_TRANSITIONS[self.state]

    def transition_to(self, next_state: OrderState) -> None:
        if not self.can_transition_to(next_state):
            raise InvalidTransitionError(self.state, next_state)
        self.state = next_state