from __future__ import annotations

from dataclasses import dataclass

from .models import Order


@dataclass(frozen=True)
class ValidationResult:
    ok: bool
    errors: tuple[str, ...] = ()


def validate_order(order: Order) -> ValidationResult:
    errors: list[str] = []

    if not order.order_id.strip():
        errors.append("order_id must not be empty")
    if not order.customer_id.strip():
        errors.append("customer_id must not be empty")
    if not order.items:
        errors.append("order must contain at least one item")

    for item in order.items:
        if item.quantity <= 0:
            errors.append(f"{item.sku}: quantity must be positive")
        if item.unit_price < 0:
            errors.append(f"{item.sku}: unit price must not be negative")

    if order.items and order.total <= 0:
        errors.append("order total must be positive")

    return ValidationResult(ok=not errors, errors=tuple(errors))