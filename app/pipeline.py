from __future__ import annotations

from dataclasses import dataclass

from .models import Order, OrderState
from .payment import FakePaymentGateway, PaymentGateway, PaymentLedger, PaymentReceipt
from .validator import validate_order


@dataclass(frozen=True)
class PipelineOutcome:
    order_id: str
    final_state: OrderState
    message: str
    receipt: PaymentReceipt | None = None


class OrderPipeline:
    def __init__(self, gateway: PaymentGateway | None = None) -> None:
        self.gateway = gateway or FakePaymentGateway()
        self.ledger = PaymentLedger()

    def process(self, order: Order) -> PipelineOutcome:
        result = validate_order(order)
        if result.ok:
            order.transition_to(OrderState.VALIDATED)
        else:
            order.transition_to(OrderState.CANCELLED)
            return PipelineOutcome(order.order_id, order.state, "; ".join(result.errors))

        receipt = self.gateway.charge(order, order.total)
        self.ledger.record(order.order_id, receipt.amount, receipt.succeeded)
        if not receipt.succeeded:
            order.transition_to(OrderState.CANCELLED)
            return PipelineOutcome(
                order.order_id,
                order.state,
                receipt.failure_reason or "payment declined",
                receipt,
            )

        order.transition_to(OrderState.PAID)
        order.transition_to(OrderState.FULFILLED)
        return PipelineOutcome(
            order.order_id, order.state, "order fulfilled", receipt
        )