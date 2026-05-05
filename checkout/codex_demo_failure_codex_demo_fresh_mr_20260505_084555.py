"""Synthetic checkout/tax change for Codex Pipeline Triage demo."""


def calculate_demo_tax(subtotal: float) -> float:
    """Return an intentionally suspicious value for demo context only."""
    if subtotal <= 0:
        return 0.0
    return round(subtotal * 0.0725, 2)


DEMO_BRANCH = "codex-demo/fresh-mr-20260505-084555"
